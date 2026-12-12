# 🏀 Cancha 2027 — Todo público

Aplicación lista para un repositorio **público de GitHub** y una app **pública de Streamlit Community Cloud**. Sin contraseña ni configuración de Secrets.

**Nuevo: Jugadores → Alto rendimiento**, con perfiles juveniles y mayores, técnica individual y app/Excel de lanzamiento. Instrucciones completas en [ALTO_RENDIMIENTO.md](ALTO_RENDIMIENTO.md).

## Qué puede abrir cualquiera

- **Jugadores / Formación:** 32 fichas y 16 recorridos, por categoría, momento y material.
- **Jugadores / Alto rendimiento:** 16 fichas avanzadas, 8 rutinas y registro de tiro con estadísticas, mapa y evolución. Los registros personales se guardan en el navegador, no se hacen públicos ni se envían al servidor. Exportación JSON/CSV; Excel independiente incluido.
- **Planificación:** las 540 sesiones, diagramas por pasos, filtros y exportación JSON.
- **Documentos:** PDF y Word del proyecto, guía para familias y biblioteca individual; dos presentaciones PowerPoint y Excel con sesiones/plantillas vacías de seguimiento.
- **QR:** generación de códigos públicos con la URL definitiva que ingreses.

**Cualquiera podrá ver, descargar y copiar todo lo que subas a este repositorio.** No hay un área privada. La app no exige cuenta propia ni almacena registros personales en el servidor. El módulo de lanzamiento guarda series en el navegador, sin nombres, cuando permite almacenamiento; otra persona que use ese navegador puede verlas. Respaldo JSON obligatorio para traslado o recuperación. No hay sincronización en nube.

No se incluyen informes con enlaces privados de Drive, listas de jugadores, cobros, evaluaciones reales ni datos médicos. No subas las planillas una vez completadas con datos personales. Este despliegue no necesita acceso a tu Drive ni cambia sus permisos.

## Publicar desde cero

1. Descomprimí `Cancha_GitHub_Streamlit_Publico.zip`.
2. En GitHub creá un repositorio y marcá **Public**.
3. Subí el contenido descomprimido, no el ZIP. `app.py` debe quedar en la raíz del repositorio.
4. Verificá que se hayan cargado `assets/`, `documentos/`, `requirements.txt` y `.streamlit/config.toml`. Los archivos que empiezan con punto pueden estar ocultos; si no se subieron, crealos desde **Add file → Create new file** con su nombre/ruta exactos.
5. Entrá a **https://share.streamlit.io/** y elegí **Create app**.
6. Seleccioná el repositorio, su rama principal y como archivo de entrada **`app.py`**.
7. En Advanced settings, usá Python **3.13** si está disponible. **No hace falta configurar Secrets ni contraseña.**
8. Elegí **Deploy**, esperá la instalación y abrí la URL real asignada.
9. En acceso/Sharing de Streamlit, comprobá que la app sea pública. Probala desde ventana privada o desde otro teléfono.

### Si ya habías subido la versión con contraseña

Reemplazá su contenido por esta versión y confirmá los cambios en la rama desplegada. Eliminá el ejemplo de secretos anterior y los tests anteriores, si quedaron. `app.py` ya no consulta `COACH_PASSWORD` ni muestra formulario de acceso. Podés borrar ese secreto del panel de Streamlit porque dejó de utilizarse.

No subas tu archivo local `.streamlit/secrets.toml`, aunque la app nueva no lo use. Comprobá que los archivos de la nueva carpeta estén en la raíz correcta y que Streamlit despliegue esa rama. Reutilizar el mismo despliegue puede conservar la URL, pero siempre probala.

## Generar los QR definitivos

1. Abrí **QR** en el menú de la app publicada.
2. Pegá la URL real de Streamlit, sin parámetros ni fragmentos.
3. Elegí temporada/vacaciones y con/sin aro.
4. Descargá el ZIP con un QR general, uno por categoría y el listado de destinos.
5. Escaneá los cinco desde otro teléfono antes de imprimir.

No usar el enlace de GitHub ni la vista temporal de Arena como destino. Si cambia la URL pública, regenerá los QR. No se generaron códigos definitivos porque todavía no hay URL publicada en tu cuenta.

## Archivos

```text
app.py
requirements.txt
README.md
.gitignore
.streamlit/config.toml
assets/portal.html
assets/entrenador.html
documentos/...
tests/test_public.py
```

## Ejecutar y probar localmente

```bash
python -m pip install -r requirements.txt
streamlit run app.py
python -m unittest discover -s tests -v
# Opcional, si tenés Node.js:
node tests/test_shooting_core.cjs
```

Versión probada: Python 3.13 y Streamlit 1.68.0.

## Alcance

La planificación conserva sus límites: días/fixture/reglamento/edades y cargas deben confirmarse; Ameba, ayuda por fondo y saques no se completaron por suposición. Los documentos pueden mencionar la organización privada del paquete original: eso no significa que esta app o repositorio tengan áreas ocultas. Los informes de fuentes privadas simplemente no se distribuyen aquí.

La app histórica no se sobrescribió ni migró. Este proyecto ofrece visor de sesiones, biblioteca y documentos, no todas las funciones de edición y PWA anteriores. Streamlit necesita internet y puede tener reinicios o límites de disponibilidad. No hay guardado de registros personales en el servidor; los registros del módulo de tiro viven en el navegador. Descargar la app HTML o cambiar de dominio no los traslada: exportar e importar JSON.

**Estado:** paquete preparado y probado localmente; no subido ni desplegado en tus cuentas desde esta sesión.

Documentación oficial: https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app
