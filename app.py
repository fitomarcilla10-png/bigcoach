"""Cancha 2027: portal público y visor docente protegido.
Repositorio PRIVADO requerido: la contraseña de la app no cifra los archivos de GitHub.
No colocar datos personales de jugadores en este proyecto.
"""
from __future__ import annotations
import hmac
import io
import json
import time
import zipfile
from pathlib import Path
from urllib.parse import urlencode, urlsplit, urlunsplit

import qrcode
import streamlit as st

ROOT = Path(__file__).resolve().parent
CATEGORIES = ("U11", "U13", "U15", "U17")
MODES = ("temporada", "vacaciones")
MATERIAL = ("con_aro", "sin_aro")

st.set_page_config(page_title="Cancha · Desarrollo 2027", page_icon="🏀", layout="wide")
st.markdown("""<style>
.block-container{padding-top:1.4rem;max-width:1280px}
[data-testid="stSidebar"]{border-right:1px solid #cbded3}
</style>""", unsafe_allow_html=True)


def secret(name: str) -> str:
    try:
        value = st.secrets.get(name, "")
        return str(value) if value else ""
    except (FileNotFoundError, st.errors.StreamlitSecretNotFoundError):
        return ""


def query_choice(name: str, choices: tuple, default: str) -> str:
    value = st.query_params.get(name, default)
    return value if value in choices else default


def password_ready(password: str) -> bool:
    return len(password) >= 16 and not password.startswith("CAMBIAR_")


def authenticated() -> bool:
    """Comprobación de servidor; no enviar visor docente antes de autenticar."""
    expected = secret("COACH_PASSWORD")
    if not password_ready(expected):
        st.warning("Área de entrenador cerrada: falta configurar COACH_PASSWORD con una clave propia de al menos 16 caracteres en Secrets de Streamlit. El portal público sigue disponible.")
        return False
    # Invalidar sesión si cambia la contraseña en el servidor.
    import hashlib
    fingerprint = hashlib.sha256(expected.encode("utf-8")).hexdigest()
    if st.session_state.get("coach_authenticated") and hmac.compare_digest(
        st.session_state.get("coach_fingerprint", ""), fingerprint
    ):
        return True
    st.session_state["coach_authenticated"] = False
    until = st.session_state.get("coach_wait_until", 0.0)
    if until > time.time():
        st.warning("Esperá un minuto antes de volver a intentar el acceso.")
        return False
    with st.form("coach_login", clear_on_submit=True):
        st.subheader("Acceso del entrenador")
        entered = st.text_input("Contraseña del entrenador", type="password", key="coach_password_input")
        submitted = st.form_submit_button("Ingresar")
    if submitted:
        if hmac.compare_digest(entered.encode("utf-8"), expected.encode("utf-8")):
            st.session_state["coach_authenticated"] = True
            st.session_state["coach_fingerprint"] = fingerprint
            st.session_state["coach_attempts"] = 0
            st.rerun()
        else:
            attempts = st.session_state.get("coach_attempts", 0) + 1
            st.session_state["coach_attempts"] = attempts
            if attempts >= 5:
                st.session_state["coach_wait_until"] = time.time() + 60
                st.session_state["coach_attempts"] = 0
            st.error("La contraseña no es correcta.")
    st.caption("Acceso básico con clave compartida, no cuentas individuales ni control médico. La pausa por intentos es por sesión, no una protección global contra ataques. No usar para datos sensibles de menores.")
    return False


def valid_base(raw: str) -> str:
    u = urlsplit(raw.strip())
    host = (u.hostname or "").lower()
    if (u.scheme != "https" or not host or u.username or u.password or u.query or u.fragment
            or host in {"localhost", "127.0.0.1", "drive.google.com", "docs.google.com"}
            or host.endswith(".e2b.app") or host.endswith("example.com")
            or "TU-APP" in raw.upper()):
        raise ValueError("Ingresá la URL HTTPS real y estable de tu app, sin parámetros, fragmentos, credenciales ni enlaces de Drive o vistas temporales.")
    return urlunsplit((u.scheme, u.netloc, u.path or "/", "", ""))


def public_url(base: str, category: str | None = None, mode: str = "temporada", material: str = "con_aro") -> str:
    params = {"vista": "jugadores"}
    if category:
        params.update(categoria=category, momento=mode, material=material)
    return base + "?" + urlencode(params)


def qr_bytes(url: str) -> bytes:
    qr = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_M, box_size=9, border=4)
    qr.add_data(url)
    qr.make(fit=True)
    buf = io.BytesIO()
    qr.make_image(fill_color="black", back_color="white").save(buf, format="PNG")
    return buf.getvalue()


def qr_panel() -> None:
    st.subheader("QR para jugadores")
    st.write("Generá códigos solo cuando la app esté publicada. Los destinos abren el portal público; nunca incluyen la contraseña ni el área docente.")
    raw = st.text_input("URL definitiva publicada", value=secret("PUBLIC_BASE_URL"), placeholder="Pegá la dirección real de tu app en Streamlit")
    a, b = st.columns(2)
    mode = a.selectbox("Momento del recorrido QR", MODES, format_func=str.capitalize, key="qr_mode")
    material = b.selectbox("Material del recorrido QR", MATERIAL, format_func=lambda x: "Con aro" if x == "con_aro" else "Sin aro / poco material", key="qr_material")
    if not raw:
        st.info("Todavía no se generaron QR: falta la dirección publicada.")
        return
    try:
        base = valid_base(raw)
    except ValueError as exc:
        st.error(str(exc))
        return
    links = {"General": public_url(base)}
    links.update({cat: public_url(base, cat, mode, material) for cat in CATEGORIES})
    bundle = io.BytesIO()
    with zipfile.ZipFile(bundle, "w", zipfile.ZIP_DEFLATED) as z:
        for name, url in links.items():
            z.writestr(name + ".png", qr_bytes(url))
        z.writestr("destinos.json", json.dumps(links, ensure_ascii=False, indent=2))
        z.writestr("LEER.txt", "Probar los cinco QR desde otro teléfono sin sesión de entrenador antes de imprimir. Son enlaces públicos; no contienen clave. Si cambia la URL, regenerarlos.")
    st.download_button("Descargar los 5 QR y destinos (ZIP)", bundle.getvalue(), file_name="Cancha_QR_jugadores.zip", mime="application/zip")
    category = st.selectbox("Vista previa del código", tuple(links), key="qr_preview")
    st.image(qr_bytes(links[category]), width=260)
    st.link_button("Probar destino", links[category])
    st.code(links[category], language=None)
    st.caption("Generación local en el servidor: no se envían los enlaces a un generador externo. La generación no verifica automáticamente disponibilidad del sitio ni escaneo en otro teléfono.")


with st.sidebar:
    st.title("🏀 Cancha 2027")
    default_view = "Entrenador" if st.query_params.get("vista") == "entrenador" else "Jugadores"
    view = st.radio("Área", ("Jugadores", "Entrenador"), index=0 if default_view == "Jugadores" else 1)
    st.caption("U11 · U13 · U15 · U17 masculino")
    if view == "Jugadores":
        category = st.selectbox("Categoría", CATEGORIES, index=CATEGORIES.index(query_choice("categoria", CATEGORIES, "U11")))
        mode = st.selectbox("Momento", MODES, index=MODES.index(query_choice("momento", MODES, "temporada")), format_func=str.capitalize)
        material = st.selectbox("Material", MATERIAL, index=MATERIAL.index(query_choice("material", MATERIAL, "con_aro")), format_func=lambda x: "Con aro" if x == "con_aro" else "Sin aro / poco material")
    st.divider()
    st.caption("Propuesta formativa. Fechas y reglamento a confirmar. Sin datos personales de jugadores.")

if view == "Jugadores":
    st.query_params.update(vista="jugadores", categoria=category, momento=mode, material=material)
    st.caption("Portal público · Elegí recorrido en el menú lateral. En celular abrí el menú con la flecha de arriba a la izquierda. No hace falta contraseña.")
    text = (ROOT / "assets" / "portal.html").read_text(encoding="utf-8")
    # El componente vive en un iframe: el QR usa query params de Streamlit y se traducen al recorrido interno.
    selection = json.dumps(f"{category}-{mode}-{material}")
    # En Streamlit, el menú lateral es la única selección visible: así la URL compartida refleja el recorrido.
    text = text.replace("</style>", ".bar label{display:none}</style>", 1)
    text = text.replace("const hash=decodeURIComponent(location.hash.slice(1));", "const hash=" + selection + ";")
    st.iframe(text, height="content", alt="Biblioteca individual por categoría")
    st.caption("Las fichas también funcionan sin videos; los enlaces externos requieren conexión. Streamlit en sí necesita internet.")
else:
    st.query_params["vista"] = "entrenador"
    st.title("Área del entrenador")
    if authenticated():
        if st.button("Cerrar sesión", key="logout"):
            for key in ("coach_authenticated", "coach_fingerprint", "coach_password_input"):
                st.session_state.pop(key, None)
            st.rerun()
        tab_plan, tab_qr, tab_notes = st.tabs(("540 sesiones", "Generar QR", "Alcance y seguridad"))
        with tab_plan:
            st.caption("Visor v2 protegido por sesión. El calendario y las cargas son propuestas sujetas a revisión.")
            # Esta lectura y el envío del visor al navegador ocurren SOLO después de autenticar.
            teacher_html = (ROOT / "assets" / "entrenador.html").read_text(encoding="utf-8")
            st.iframe(teacher_html, height="content", alt="Plan revisado de 540 sesiones")
        with tab_qr:
            qr_panel()
        with tab_notes:
            st.warning("El repositorio debe ser PRIVADO. Si es público, cualquiera puede leer assets/entrenador.html sin pasar por esta contraseña. La clave protege la interfaz, no cifra el repositorio ni impide a un usuario autorizado exportar contenido.")
            st.write("No se incluyen informes ni enlaces privados de Drive, listas de jugadores, cobros, datos de salud o fotos de menores. No subirlos al repositorio.")
            st.write("La app histórica no se migró ni sobrescribió. Este despliegue incluye un visor revisado y el portal individual; no incorpora todas las herramientas de edición, PWA y guardado de la app anterior.")
            st.write("Pendientes: fixture, días reales, edades y reglamento, coordinación de doble categoría, descansos anuales y reglas tácticas incompletas. Ameba no está operacionalizada por suposición.")
            st.write("La contraseña es compartida, sin identificación individual. Para usos con información sensible, utilizar autenticación individual y controles adicionales; no adaptar esta puerta básica para historias clínicas ni datos de menores.")
