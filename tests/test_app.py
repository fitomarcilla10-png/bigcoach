"""Pruebas locales. La clave de prueba NO es una credencial de despliegue."""
from pathlib import Path
import unittest
from streamlit.testing.v1 import AppTest

ROOT = Path(__file__).resolve().parents[1]
TEST_PASSWORD = "test-only-not-a-production-secret-2027"


class CanchaTests(unittest.TestCase):
    def app(self, configured=False):
        app = AppTest.from_file(str(ROOT / "app.py"), default_timeout=15)
        if configured:
            app.secrets["COACH_PASSWORD"] = TEST_PASSWORD
        return app.run()

    def enter_coach(self, app):
        app.radio[0].set_value("Entrenador").run()
        return app

    def login(self, app):
        self.enter_coach(app)
        app.text_input[0].set_value(TEST_PASSWORD)
        app.button[0].click().run()
        return app

    def test_public_without_secrets(self):
        app = self.app()
        self.assertEqual(len(app.exception), 0)
        self.assertEqual(app.radio[0].value, "Jugadores")
        self.assertEqual(len(app.get("iframe")), 1)

    def test_teacher_closed_without_secrets(self):
        app = self.enter_coach(self.app())
        self.assertEqual(len(app.exception), 0)
        self.assertEqual(len(app.get("iframe")), 0)
        self.assertTrue(any("Área de entrenador cerrada" in x.value for x in app.warning))

    def test_authentication_and_logout(self):
        app = self.enter_coach(self.app(configured=True))
        self.assertEqual(len(app.get("iframe")), 0)
        app.text_input[0].set_value("wrong-test-password")
        app.button[0].click().run()
        self.assertEqual(len(app.get("iframe")), 0)
        self.assertEqual(len(app.error), 1)
        app.text_input[0].set_value(TEST_PASSWORD)
        app.button[0].click().run()
        self.assertTrue(app.session_state["coach_authenticated"])
        self.assertEqual(len(app.get("iframe")), 1)
        self.assertEqual(len(app.tabs), 3)
        self.assertEqual(len(app.exception), 0)
        app.button[0].click().run()
        self.assertFalse(app.session_state["coach_authenticated"])
        self.assertEqual(len(app.get("iframe")), 0)

    def test_qr_query_selection(self):
        app = AppTest.from_file(str(ROOT / "app.py"))
        app.query_params.update(vista="jugadores", categoria="U17", momento="vacaciones", material="sin_aro")
        app.run()
        self.assertEqual([x.value for x in app.selectbox], ["U17", "vacaciones", "sin_aro"])
        self.assertEqual(len(app.exception), 0)

    def test_bad_query_falls_back(self):
        app = AppTest.from_file(str(ROOT / "app.py"))
        app.query_params.update(categoria="<script>no</script>", momento="otro", material="otro")
        app.run()
        self.assertEqual([x.value for x in app.selectbox], ["U11", "temporada", "con_aro"])

    def test_qr_rejects_localhost_and_accepts_test_destination(self):
        app = self.login(self.app(configured=True))
        app.text_input[0].set_value("https://localhost/").run()
        self.assertTrue(any("URL HTTPS real" in x.value for x in app.error))
        # .invalid es un dominio reservado de prueba, no una app publicada.
        app.text_input[0].set_value("https://prueba.invalid/").run()
        self.assertEqual(len(app.exception), 0)
        self.assertGreaterEqual(len(app.get("download_button")), 1)
        self.assertTrue(app.code[0].value.startswith("https://prueba.invalid/?vista=jugadores"))
        self.assertNotIn(TEST_PASSWORD, app.code[0].value)

    def test_repository_safety(self):
        for path in (ROOT / "assets").glob("*.html"):
            text = path.read_text(encoding="utf-8")
            self.assertNotIn("drive.google.com", text)
            self.assertNotIn("docs.google.com", text)
            self.assertNotIn(TEST_PASSWORD, text)
        self.assertIn("enableStaticServing = false", (ROOT / ".streamlit/config.toml").read_text())
        self.assertIn(".streamlit/secrets.toml", (ROOT / ".gitignore").read_text())
        self.assertFalse((ROOT / ".streamlit/secrets.toml").exists())


if __name__ == "__main__":
    unittest.main()
