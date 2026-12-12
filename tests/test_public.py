from pathlib import Path
import unittest
from streamlit.testing.v1 import AppTest

ROOT = Path(__file__).resolve().parents[1]

class PublicTests(unittest.TestCase):
    def test_all_areas_without_password(self):
        app = AppTest.from_file(str(ROOT / 'app.py'), default_timeout=20).run()
        self.assertEqual(len(app.exception), 0)
        for label in ['Jugadores', 'Planificación', 'Documentos', 'QR']:
            app.radio[0].set_value(label).run()
            self.assertEqual(len(app.exception), 0, label)
            self.assertFalse(any(getattr(x, 'label', '') == 'Contraseña del entrenador' for x in app.text_input))
            if label in ['Jugadores', 'Planificación']:
                self.assertEqual(len(app.get('iframe')), 1)
            if label == 'Documentos':
                self.assertGreaterEqual(len(app.get('download_button')), 10)

    def test_deep_link(self):
        app = AppTest.from_file(str(ROOT / 'app.py'))
        app.query_params.update(vista='jugadores', categoria='U17', momento='vacaciones', material='sin_aro')
        app.run()
        self.assertEqual([x.value for x in app.selectbox], ['U17', 'vacaciones', 'sin_aro'])

    def test_advanced_public_program(self):
        app = AppTest.from_file(str(ROOT / 'app.py'))
        app.query_params.update(vista='jugadores', programa='alto_rendimiento', perfil='mayores')
        app.run()
        self.assertEqual(len(app.exception), 0)
        self.assertEqual(app.radio[1].value, 'Alto rendimiento')
        self.assertEqual(len(app.get('iframe')), 1)
        self.assertEqual(len(app.get('download_button')), 2)
        app.radio[1].set_value('Formación').run()
        self.assertEqual(len(app.exception), 0)
        self.assertEqual(len(app.selectbox), 3)
        app.radio[1].set_value('Alto rendimiento').run()
        self.assertEqual(len(app.get('download_button')), 2)

    def test_no_private_source_links_or_secrets(self):
        for path in (ROOT / 'assets').glob('*.html'):
            text = path.read_text(encoding='utf-8')
            self.assertNotIn('drive.google.com', text)
            self.assertNotIn('docs.google.com', text)
        code = (ROOT / 'app.py').read_text(encoding='utf-8')
        self.assertNotIn('st.secrets', code)
        self.assertNotIn('COACH_PASSWORD', code)
        self.assertFalse((ROOT / '.streamlit/secrets.toml').exists())

if __name__ == '__main__':
    unittest.main()
