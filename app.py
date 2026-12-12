"""Cancha 2027 — aplicación y repositorio totalmente públicos.
Sin contraseña, sin cuentas propias, sin datos personales de jugadores.
"""
from __future__ import annotations
import io
import json
import zipfile
from pathlib import Path
from urllib.parse import urlencode, urlsplit, urlunsplit
import qrcode
import streamlit as st

ROOT = Path(__file__).resolve().parent
CATEGORIES = ("U11", "U13", "U15", "U17")
MODES = ("temporada", "vacaciones")
MATERIAL = ("con_aro", "sin_aro")
st.set_page_config(page_title="Cancha · Básquet 2027", page_icon="🏀", layout="wide")
st.markdown("<style>.block-container{padding-top:1.4rem;max-width:1280px}[data-testid='stSidebar']{border-right:1px solid #cbded3}</style>", unsafe_allow_html=True)

def query_choice(name: str, choices: tuple, default: str) -> str:
    value = st.query_params.get(name, default)
    return value if value in choices else default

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
    raw = st.text_input("URL definitiva publicada", value="", placeholder="Pegá la dirección real de tu app en Streamlit")
    target = st.selectbox("Programa del enlace QR", ["Formación", "Alto rendimiento"], key="qr_program")
    if target == "Alto rendimiento":
        st.caption("Este QR abre Alto rendimiento. Momento y material se eligen dentro del módulo; los selectores siguientes corresponden a los QR de Formación.")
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
    if target == "Alto rendimiento":
        links = {"Alto_rendimiento": base + "?" + urlencode({"vista": "jugadores", "programa": "alto_rendimiento"})}
        for label, profile in [("Juveniles", "juvenil"), ("Mayores", "mayores")]:
            links[label] = base + "?" + urlencode({"vista": "jugadores", "programa": "alto_rendimiento", "perfil": profile})
    else:
        links = {"General": public_url(base)}
        links.update({cat: public_url(base, cat, mode, material) for cat in CATEGORIES})
    bundle = io.BytesIO()
    with zipfile.ZipFile(bundle, "w", zipfile.ZIP_DEFLATED) as z:
        for name, url in links.items():
            z.writestr(name + ".png", qr_bytes(url))
        z.writestr("destinos.json", json.dumps(links, ensure_ascii=False, indent=2))
        z.writestr("LEER.txt", "Probar todos los QR desde otro teléfono antes de imprimir. Son enlaces públicos; no contienen clave. Si cambia la URL, regenerarlos.")
    st.download_button("Descargar los QR y destinos (ZIP)", bundle.getvalue(), file_name="Cancha_QR_jugadores.zip", mime="application/zip")
    category = st.selectbox("Vista previa del código", tuple(links), key="qr_preview")
    st.image(qr_bytes(links[category]), width=260)
    st.link_button("Probar destino", links[category])
    st.code(links[category], language=None)
    st.caption("Generación local en el servidor: no se envían los enlaces a un generador externo. La generación no verifica automáticamente disponibilidad del sitio ni escaneo en otro teléfono.")

AREAS = {"Jugadores": "jugadores", "Planificación": "planificacion", "Documentos": "documentos", "QR": "qr"}
with st.sidebar:
    st.title("🏀 Cancha 2027")
    chosen = st.query_params.get("vista", "jugadores")
    labels = list(AREAS)
    default = next((name for name, value in AREAS.items() if value == chosen), "Jugadores")
    if "public_area" not in st.session_state:
        st.session_state["public_area"] = default
    area = st.radio("Área pública", labels, key="public_area")
    st.caption("El contenido del proyecto es público y no requiere contraseña. Los registros personales de tiro quedan en tu navegador.")
    if area == "Jugadores":
        if "player_program" not in st.session_state:
            st.session_state["player_program"] = "Alto rendimiento" if st.query_params.get("programa") == "alto_rendimiento" else "Formación"
        program = st.radio("Programa de jugadores", ["Formación", "Alto rendimiento"], key="player_program")
        if program == "Formación":
            for key, param, choices, fallback in [("player_cat", "categoria", CATEGORIES, "U11"), ("player_mode", "momento", MODES, "temporada"), ("player_material", "material", MATERIAL, "con_aro")]:
                if key not in st.session_state:
                    st.session_state[key] = query_choice(param, choices, fallback)
            category = st.selectbox("Categoría", CATEGORIES, key="player_cat")
            mode = st.selectbox("Momento", MODES, key="player_mode", format_func=str.capitalize)
            material = st.selectbox("Material", MATERIAL, key="player_material", format_func=lambda x: "Con aro" if x == "con_aro" else "Sin aro / poco material")
    st.divider()
    st.caption("U11 · U13 · U15 · U17 masculino. Propuesta sujeta a calendario, reglamento y recuperación de cada jugador.")
st.query_params["vista"] = AREAS[area]

if area == "Jugadores":
    if program == "Alto rendimiento":
        st.query_params["programa"] = "alto_rendimiento"
        st.caption("Juveniles avanzados y mayores / primera. Técnica, lanzamiento y seguimiento personal; no es volumen extra automático.")
        text = (ROOT / "assets/alto_rendimiento.html").read_text(encoding="utf-8")
        initial = "Mayores / primera" if st.query_params.get("perfil") == "mayores" else "Juvenil avanzado"
        text = text.replace('const INITIAL_PROFILE="";', 'const INITIAL_PROFILE=' + json.dumps(initial) + ';')
        st.iframe(text, height="content", alt="Alto rendimiento y seguimiento personal de lanzamiento")
        st.download_button("Descargar app de lanzamiento (HTML autónomo)", (ROOT / "assets/alto_rendimiento.html").read_bytes(), file_name="Cancha_Alto_Rendimiento.html", mime="text/html")
        st.download_button("Descargar planilla Excel de lanzamiento y seguimiento", (ROOT / "documentos/Alto_rendimiento_lanzamiento_y_seguimiento.xlsx").read_bytes(), file_name="Alto_rendimiento_lanzamiento_y_seguimiento.xlsx")
        st.caption("Los registros permanecen en el navegador cuando permite almacenamiento. No hay sincronización en nube. Descargar el HTML, cambiar de dominio o usar otro navegador NO traslada tus registros: exportá JSON e importalo en el destino. La app HTML descargada funciona sin internet.")
    else:
        st.query_params.update(programa="formacion", categoria=category, momento=mode, material=material)
        st.caption("Portal público. Elegí recorrido en el menú lateral; en celular, abrilo con la flecha superior izquierda.")
        text = (ROOT / "assets/portal.html").read_text(encoding="utf-8")
        text = text.replace("</style>", ".bar label{display:none}</style>", 1)
        text = text.replace("const hash=decodeURIComponent(location.hash.slice(1));", "const hash=" + json.dumps(f"{category}-{mode}-{material}") + ";")
        st.iframe(text, height="content", alt="Biblioteca individual por categoría")
        st.caption("Streamlit requiere internet. Los videos son referencias externas y no son necesarios para leer las fichas.")
elif area == "Planificación":
    st.title("Planificación pública · 540 sesiones")
    st.info("Acceso abierto: cualquiera puede ver, exportar y copiar estas sesiones. No contiene datos personales de jugadores.")
    text = (ROOT / "assets/entrenador.html").read_text(encoding="utf-8")
    st.iframe(text, height="content", alt="Plan revisado de 540 sesiones")
elif area == "Documentos":
    st.title("Documentos públicos del proyecto")
    st.write("Proyecto técnico, guía para familias, biblioteca individual, presentaciones, planilla de sesiones/seguimiento y planilla de lanzamiento avanzado. Las hojas de seguimiento están vacías: no incluyen registros reales de jugadores.")
    files = sorted((ROOT / "documentos").iterdir())
    for path in files:
        if not path.is_file():
            continue
        label = path.stem.replace("_", " ") + " · " + path.suffix[1:].upper()
        st.download_button(label, path.read_bytes(), file_name=path.name, key="doc_" + path.name)
    bundle = io.BytesIO()
    with zipfile.ZipFile(bundle, "w", zipfile.ZIP_DEFLATED) as z:
        for path in files:
            if path.is_file():
                z.write(path, path.name)
    st.download_button("Descargar todos los documentos (ZIP)", bundle.getvalue(), file_name="Cancha_documentos_publicos.zip", mime="application/zip")
    st.warning("No subir a un repositorio público nombres, fotos, listas, evaluaciones individuales ni información médica de menores. Las planillas completadas deben guardarse fuera de este proyecto público.")
else:
    st.title("Generador público de QR")
    qr_panel()
