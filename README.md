# 🏀 Cancha 2027 — GitHub + Streamlit

Portal público para jugadores y visor de 540 sesiones con acceso de entrenador por contraseña.

**Estado de entrega:** preparado y probado localmente. Este paquete NO está subido a tu cuenta de GitHub ni publicado en tu cuenta de Streamlit. La vista previa de Arena es temporal, no la dirección definitiva para los QR.

## 1. Qué incluye

- Portal individual: 32 fichas y 16 recorridos, U11/U13/U15/U17, con/sin aro, vacaciones/temporada.
- Área de entrenador: visor v2 de 540 sesiones, filtros, exportación JSON y diagramas tácticos por pasos.
- Generador de 5 QR (general + cuatro categorías), con selección de momento/material y descarga ZIP.
- Contraseña configurada en **Secrets de Streamlit**, no en GitHub.
- Sin listas de jugadores, datos de salud, informes de investigación ni enlaces privados de Drive.

**No es toda la app histórica:** no migra guardados ni incluye todas sus funciones de edición/PWA. Streamlit requiere internet; este despliegue no funciona como una PWA offline. Los objetivos, fechas y cargas siguen siendo propuestas. No se completaron por suposición las reglas tácticas pendientes.

## 2. Antes de empezar: privacidad

### El repositorio debe ser PRIVADO

La aplicación pide contraseña antes de enviar el visor docente al navegador. Pero el archivo `assets/entrenador.html` contiene las sesiones: **si el repositorio fuera público, cualquiera podría leerlas desde GitHub**.

La contraseña protege la interfaz de la app, no cifra los archivos ni impide que una persona autorizada copie o exporte contenido. Es una clave compartida, no cuentas individuales. No usar este esquema para datos personales o médicos de menores.

El código no necesita conexión a Drive. No subas el ZIP original del proyecto, documentos privados, credenciales, `.env` ni un `secrets.toml` real.

## 3. Subir a GitHub desde el navegador

1. Descargá y descomprimí `Cancha_GitHub_Streamlit.zip` en tu computadora.
2. En GitHub elegí **New repository**.
3. Elegí un nombre propio, por ejemplo `cancha-2027`, y marcá **Private**. Creá el repositorio. No hace falta agregar otro README inicial.
4. En el repositorio: **Add file → Upload files**. Subí el **contenido descomprimido**, no el ZIP ni una carpeta exterior adicional.
5. Confirmá la carga con **Commit changes** en la rama principal. Si GitHub te propone el nombre `main`, mantenelo.
6. Verificá la estructura que aparece abajo. `app.py` debe estar en la raíz del repositorio.

Las carpetas/archivos que empiezan con punto pueden quedar ocultos en el explorador. Si no se cargaron `.streamlit/config.toml` o `.gitignore`, crealos desde **Add file → Create new file** usando esos nombres exactos y copiando el contenido del paquete. El ejemplo de secretos es opcional; nunca subir un secreto real.

```text
app.py
requirements.txt
README.md
.gitignore
.streamlit/
    config.toml
    secrets.toml.example    ← solo ejemplo, no clave activa
assets/
    portal.html
    entrenador.html
tests/
    test_app.py
```

No cambies el repositorio a público para resolver un error de autorización. Si Streamlit no accede al repositorio privado, revisá los permisos de la integración GitHub/Streamlit.

## 4. Publicar en Streamlit Community Cloud

1. Entrá a **https://share.streamlit.io/** e iniciá sesión en tu cuenta.
2. Autorizá a Streamlit a leer el repositorio **privado** que acabás de crear. Puede requerir habilitar acceso a repositorios privados u obtener autorización de la organización, según la cuenta.
3. Elegí **Create app** y la opción de desplegar desde un repositorio.
4. Seleccioná tu repositorio, la rama principal y como **Main file path** escribí exactamente:

```text
app.py
```

5. En **Advanced settings**, elegí Python **3.13** si está disponible (versión probada: 3.13) y abrí **Secrets**.
6. Agregá una clave `COACH_PASSWORD`, con un valor propio aleatorio de al menos 16 caracteres. Ideal: 24 o más generados por un gestor de contraseñas. Formato TOML: nombre de clave, signo igual y valor entre comillas.
7. No uses el valor de `secrets.toml.example`: empieza con `CAMBIAR_` y la aplicación lo rechaza deliberadamente. No pegues la clave en el chat ni la guardes en el README o el repositorio.
8. Guardá los secretos y elegí **Deploy**. Esperá a que termine la instalación.
9. Copiá la URL real que Streamlit te asigne. No hay ninguna dirección definitiva creada de antemano en este paquete.

### Visibilidad de la app y del repositorio: son cosas diferentes

Para que las familias entren sin invitación individual, la **app** debe permitir acceso público desde su configuración de acceso/Sharing. El **repositorio de GitHub sigue privado**. El área de entrenador conserva su contraseña dentro de esa app.

Si el panel de tu cuenta no permite esta combinación, detené la publicación y revisá las opciones de acceso de la cuenta: no hagas público el repositorio como atajo.

Si no configuraste la contraseña, el portal de jugadores funciona, pero el área de entrenador permanece cerrada. La app falla de forma cerrada en ese caso: no muestra el visor docente sin clave configurada.

## 5. Probar antes de compartir

Desde una ventana privada o un teléfono que no tenga tu sesión de administrador:

- Abrir la URL: debe aparecer **Jugadores**, sin contraseña.
- Elegir categoría, momento y material. Verificar que hay 8 fichas para esa categoría.
- Elegir **Entrenador**: debe pedir contraseña, sin mostrar las 540 sesiones.
- Ingresar una clave incorrecta: no debe dar acceso.
- Ingresar la clave correcta: deben aparecer las pestañas de sesiones y QR.
- Cerrar sesión: debe volver a pedir clave.
- Probar la navegación en celular y los enlaces de video que efectivamente quieras usar.

La app usa sesiones, no un «recordarme» persistente. Reinicios o desconexiones pueden requerir volver a ingresar. No hay base de datos ni almacenamiento de registros personales.

## 6. Crear los QR reales

1. Entrá al área **Entrenador** y autenticá.
2. Abrí la pestaña **Generar QR**.
3. Pegá la URL real de tu app publicada, sin parámetros (`?`) ni fragmentos (`#`). No uses un enlace de GitHub ni la vista previa de Arena.
4. Elegí **temporada/vacaciones** y **con/sin aro**.
5. Descargá el ZIP: contiene un PNG general, uno por categoría y `destinos.json`.
6. Escaneá los cinco desde otro teléfono sin sesión del entrenador antes de imprimirlos o distribuirlos.

Los enlaces usan parámetros como `vista`, `categoria`, `momento` y `material`; abren el portal público con la selección correspondiente. Nunca incluyen la contraseña. Para entregar recorridos con materiales o momentos distintos, volvé a generar el paquete con otra selección.

Opcional: agregá `PUBLIC_BASE_URL` en Secrets con la URL definitiva para no tener que escribirla cada vez. Si cambia el dominio, regenerá y volvé a probar los QR.

El generador no publica nada ni comprueba automáticamente el escaneo en un teléfono. Rechaza localhost, vistas temporales de Arena y enlaces privados de Drive.

## 7. Probar en tu computadora (opcional)

Desde la carpeta del proyecto, con Python 3.13:

```bash
python -m venv .venv
# Activar .venv según tu sistema operativo.
python -m pip install -r requirements.txt
streamlit run app.py
```

Para probar el acceso docente localmente, copiá el ejemplo a `.streamlit/secrets.toml` y reemplazá el valor por una clave propia. **Ese archivo nunca se sube a GitHub**: está incluido en `.gitignore`.

Pruebas automatizadas incluidas:

```bash
python -m unittest discover -s tests -v
```

## 8. Actualizaciones y límites

- Modificá los archivos y confirmá cambios en la rama desplegada; verificá el estado de la app y reiniciala desde el panel si hace falta.
- Los cambios a Secrets se hacen en Streamlit, no en GitHub. Si una contraseña se expone, cambiala de inmediato; eliminarla del último commit no borra el historial.
- Mantener el mismo despliegue y URL ayuda a conservar los QR. No prometer disponibilidad permanente: el servicio puede tener reinicios, suspensión o límites propios.
- La pausa tras cinco claves erróneas es por sesión y se puede eludir abriendo otra; no es un sistema global de defensa contra ataques.
- El contenido propio del visor y del portal no depende de CDNs. Los videos externos sí requieren acceso a sus sitios.
- El portal no registra nombres, esfuerzo ni datos de salud. Los registros personales se mantienen fuera de esta app.
- La contraseña no sirve para separar varios entrenadores con permisos distintos ni identificar quién descargó contenido.

## Documentación oficial consultada

- Despliegue: https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app
- Gestión de secretos: https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app/secrets-management

No se incluyeron credenciales reales ni se hicieron cambios en tus cuentas de GitHub, Streamlit o Drive.
