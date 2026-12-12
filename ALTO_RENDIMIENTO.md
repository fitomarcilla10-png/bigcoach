# Alto rendimiento · Técnica y lanzamiento

## Dónde está

En **Jugadores → Alto rendimiento**. Elegí **Juvenil avanzado** (U15/U17 con fundamentos consolidados) o **Mayores / primera**. La selección no certifica nivel ni autoriza más carga.

Hay **16 fichas técnicas** (8 por perfil) y **8 rutinas de tiro** (4 por perfil): recepción, tiro tras bote, exterior condicionado a capacidad y control comparable. Las propuestas iniciales van hasta 32 intentos por recorrido juvenil o 40 para mayores, contando libres separados de campo. No son mínimos ni deben completarse si baja calidad. El entrenador puede reducir, sustituir o quitar trabajo según prácticas, partidos y recuperación.

## Cómo usar una rutina

1. Elegí perfil, momento y material. Revisá dosis, progresiones y alternativa sin aro.
2. Elegí una rutina, no todas. Durante temporada preferí integrarla o sustituir carga; si dobla categoría, no sumar automáticamente.
3. Con aro, tocá **Usar esta rutina en el registro**. Se crea un código de sesión sin nombre.
4. Completá fecha, ámbito, protocolo, estado, oposición y **distancia real**. No se inventa la distancia reglamentaria de tu categoría.
5. Después de cada serie cargá **intentos reales y aciertos**, aunque sean cero. El formulario sugiere la serie siguiente; podés parar antes.
6. Si te equivocaste, **Editar** o **Eliminar** recalcula los resúmenes. No se agregan tiros pendientes para alcanzar un porcentaje.
7. Para otro encuentro, usá **Nueva sesión libre** o empezá otra rutina. Las series ya guardadas se conservan; un formulario sin guardar no es un registro.

Sin aro podés practicar coordinación y apoyos, pero **no se cargan intentos ni aciertos ficticios**. Para T3, usar la línea correspondiente y solo si existe ejecución estable; si te acercás y pasa a ser doble, cambiar tipo/protocolo. En libres adaptados, registrar distancia y no compararlos con libres reglamentarios.

## Qué muestra el seguimiento

- Aciertos, intentos, fallos y porcentaje por serie.
- Porcentajes separados de **TL, T2, T3** y total de campo **T2 + T3**.
- Mapa esquemático y tabla de zonas, por tipo de tiro.
- Filtros por perfil, práctica/partido, período, protocolo, tipo y oposición.
- Evolución por sesiones con **mismo perfil, ámbito, protocolo, estado, oposición, tipo, zona y distancia declarada**.
- Diferencia entre últimas dos sesiones en **puntos porcentuales**, con advertencia de muestras pequeñas. Dentro del mismo día, el código no garantiza orden horario.

**Fórmula:** porcentaje = suma de aciertos ÷ suma de intentos × 100. Ejemplo matemático, no dato de un jugador: 1/1 y 0/9 dan 1/10 = 10%, no 50%. Un 0/0 se muestra sin dato, no como 0%.

No mezclar práctica y partido, libres y campo, jugadores ni condiciones diferentes para afirmar mejora. Incluso con campos iguales, verificar balón, aro, método de pase y entorno. El porcentaje describe el resultado; no demuestra por sí solo un cambio estable de habilidad. No hay ranking ni meta universal.

## Dónde se guardan los datos

Las series viven en **localStorage del navegador** cuando está disponible. No se envían al servidor de Streamlit ni se incorporan al repositorio público. **No hay nube, cuentas ni sincronización**, y el entrenador no las recibe automáticamente.

- Un historial personal por jugador/navegador. Si varias personas comparten dispositivo, usar perfiles de navegador separados: «juvenil» y «mayores» son perfiles de entrenamiento, no cuentas de personas.
- Otra persona que use el mismo navegador puede ver el historial. No ingresar nombres, información médica ni datos sensibles.
- Borrar datos del navegador, usar modo privado, cambiar de navegador, dispositivo o dominio puede perder/separar el historial.
- Si el navegador bloquea almacenamiento o está lleno, aparece un aviso de **solo memoria**: exportar JSON antes de cerrar o recargar.
- La app HTML descargada y la app en Streamlit son ubicaciones distintas: los datos no se trasladan solos.

## Respaldo y planilla

- **JSON completo:** respaldo restaurable. Importar combina por identificador, sin duplicados; ante conflicto conserva la versión local y avisa. Guardar una copia antes de editar o borrar. No subir respaldos personales al repositorio público.
- **CSV:** análisis en otra planilla; no se reimporta a la app. Se neutralizan campos que podrían interpretarse como fórmulas. El CSV contiene registros de ambos perfiles.
- **Excel incluido:** `documentos/Alto_rendimiento_lanzamiento_y_seguimiento.xlsx`, con hojas LEER, Registro, Resumen, Sesiones, Técnica avanzada y Rutinas (más listas internas). Plantilla vacía, 2000 filas y 200 sesiones. Contiene validaciones, fórmulas ponderadas y gráfico por tipo.
- La planilla se completa independientemente: no sincroniza con la app. Para usar un CSV, abrirlo aparte y trasladar columnas de entrada deliberadamente; no sobrescribir fórmulas. No subir el Excel una vez completado al GitHub público.
- Excel o software compatible debe recalcular al abrir. Las fórmulas fueron verificadas estructuralmente, pero Python no precalcula valores. Los visores sin motor de cálculo pueden mostrar resultados vacíos hasta abrir/recalcular.

## Actualizar tu despliegue

Subí esta versión completa al mismo repositorio público, incluyendo `app.py`, los nuevos archivos de `assets/` y la nueva planilla y guía de `documentos/`. Conservá el mismo despliegue/URL si querés mantener los enlaces previos. No subir tus registros personales junto con el código.

En **QR** ahora también podés elegir **Alto rendimiento**: genera enlaces general, juvenil y mayores. Requiere la URL real publicada y prueba de escaneo; no se generó ninguna URL definitiva desde esta sesión.

La app también ofrece **Descargar app de lanzamiento (HTML autónomo)**. Ese archivo funciona sin internet, sin bibliotecas externas. Para trasladar el historial, exportar JSON en origen e importarlo en destino.

## Límites y cuidado

Dolor, fiebre, mareo, fatiga inusual o movimiento alterado: detener, avisar y valorar con el adulto/profesional correspondiente. No generar cansancio artificial para «testear fatigado», usar contacto improvisado ni hacer trabajo hasta fallar por agotamiento. Las propuestas no reemplazan programación del equipo, supervisión ni evaluación individual.
