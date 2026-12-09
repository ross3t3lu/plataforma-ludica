# STATE.md

Estado del proyecto. Léalo al iniciar cada sesión de trabajo y actualícelo al cerrarla.

## Estado actual

MVP completo, versión 1.0.0 (`app/proyecto.py`). Están implementadas las seis historias: gestión de actividades protegida para el docente (H1), contenido inicial con la clase `LOGICA` y una misión (H2), entrada del niño con sesión firmada (H3), pantalla de juego con revisión en el servidor e intentos en hora de Colombia (H4), Misiones e insignias con 60 % por actividad (H5) y reporte de progreso del docente con filtro por alias (H6). README reescrito para la versión 1.0. Verificación local: `python -m pytest -v` pasa 76 pruebas y `ruff check .` pasa.

El trabajo del taller 9 se separó en cinco ramas encadenadas, una por actividad, cada una con sus pruebas en verde: `taller-9/juego`, `taller-9/mecanica`, `taller-9/docente`, `taller-9/reporte` y `taller-9/version-1`. Sus pull requests se fusionan en ese orden. Falta verificar cada despliegue en Render, hacer el recorrido de aceptación H1 a H6 y crear la etiqueta `v1.0`. Dirección pública: https://plataforma-ludica-akfk.onrender.com

## Decisiones

| Fecha | Decisión | Motivo |
| --- | --- | --- |
| 16 | Despliegue en Render vía Blueprint | Automatizar la integración continua desde GitHub |
| 16 | Reestructuración a la raíz | Permitir que Render detecte correctamente el build |
| 2026-11-10 | Exponer GET /api/version con respuesta `{"version": ...}` | Consultar la versión de forma independiente, usando `proyecto.VERSION` como fuente única |
| 2026-12-03 | Sesiones con `SessionMiddleware` y `SECRET_KEY` de entorno | La cookie firmada impide que el niño altere su sesión para obtener permisos |
| 2026-12-03 | La revisión de cada respuesta la hace el servidor; `/jugar` no entrega la respuesta correcta | El navegador está en manos del usuario y puede leerse con las herramientas de desarrollo |
| 2026-12-03 | Fecha del intento en hora de Colombia con `sa_column=Column(DateTime)` | Render usa UTC y SQLModel rechaza fechas sin zona horaria en otras columnas |
| 2026-12-03 | Regla de la mecánica aislada en `app/servicios/mecanica.py` con `al_registrar_intento` y `progreso` | La regla se prueba y se modifica sin afectar el resto del sistema |
| 2026-12-09 | Contraseña del docente como hash PBKDF2-SHA256 (600 000 iteraciones, sal de 16 bytes) leída de `DOCENTE_CONTRASENA` | Si la base se filtra no quedan contraseñas expuestas y ningún secreto va en el código |
| 2026-12-09 | Reporte en `app/servicios/reporte.py`; la API conserva segundos y la plantilla muestra minutos | Separar la consulta de la presentación y cumplir el contrato de `test_reporte.py` |
| 2026-12-09 | Separar el trabajo consolidado en cinco ramas encadenadas, una por actividad | Cumplir un pull request por actividad con pruebas en verde en cada incremento |

## Siguiente paso

1. Fusionar en orden los pull requests de juego, mecánica, docente, reporte y versión 1.0, cada uno con el CI en verde.
2. Configurar `DOCENTE_CONTRASENA` en Render y verificar el despliegue.
3. Recorrido de aceptación H1 a H6 en Render y etiqueta `v1.0`.
4. Opcional: extra 1 (mecánica en el reporte) o extra 2 (reporte en CSV).

## Historial
### Cierres de sesión anteriores
 Se corrigió el nombre del curso en `app/proyecto.py` y se alineó la descripción contradictoria de `AGENTS.md`.
 Se desactivó el registro SQL detallado para no volcar datos de la aplicación a los logs.
 Se añadió el adaptador Psycopg 3 y la normalización de URLs PostgreSQL; Render ahora solicita `DATABASE_URL`, que debe configurarse con una base PostgreSQL persistente.
 Se actualizó el enlace público del README para que coincida con `app/proyecto.py`.
 Se agregaron pruebas de normalización de URL. La suite pasa (10 pruebas) y Ruff pasa.
 Queda pendiente configurar una base PostgreSQL en Render. No se creó una base de datos de pago sin confirmación.
 Tras acordar la publicación segura, se protegieron POST/PUT/DELETE de actividades con `ADMIN_API_KEY` y se retiró `respuesta_correcta` de todas las respuestas públicas. Se añadieron pruebas de acceso, exposición de respuestas y fallo seguro sin clave configurada. La suite pasa (13 pruebas) y Ruff pasa.
 Antes de publicar en Render, configurar `ADMIN_API_KEY` y una base PostgreSQL persistente en `DATABASE_URL`; la primera variable no está incluida en el repositorio y no se debe compartir en GitHub.
 CI detectó que las pruebas de seguridad dependían de tablas presentes en la base local. Se cambió el fixture para usar `TestClient` con lifespan y se confirmó la suite sobre una base SQLite limpia: 13 pruebas pasan y Ruff pasa.

 Se resolvió el conflicto de fusión pendiente en `POLITICA_IA.md` y se conservó una sola línea de fecha.
 Se registraron en `specs/respuestas-cliente.md` las respuestas comunes, los avatares y las reglas de Misiones e insignias del Anexo A del taller 8.
 Se redactó `specs/spec.md` con seis historias del MVP y se registró el prompt en `prompts/taller-8-actividades.md`.
 Se definieron los modelos SQLModel del MVP, la conexión a la base de datos y el diagrama entidad-relación en `specs/plan.md`.
 Se habilitó `echo=True` en el motor SQL; no fue posible borrar `plataforma.db` ni reiniciar el servidor porque el archivo sigue bloqueado y el puerto 8000 continúa atendiendo solicitudes.
 Se copiaron a `tests/aceptacion/` `conftest.py` y `test_actividades.py` del paquete del taller 8; `test_datos_iniciales.py` no se copió. Antes de implementar la API, las pruebas de actividades dieron 11 fallos esperados y 1 pasada.
 Se implementó la API H1 de actividades con esquemas Pydantic, CRUD de actividades y preguntas, y router registrado en FastAPI. La suite pasó (19 pruebas) y `ruff check .` pasó luego de corregir el orden de imports en la prueba de datos iniciales del paquete del taller 8.
 Se copió `paquete-taller8/tests/aceptacion/test_datos_iniciales.py` a `tests/aceptacion/test_datos_iniciales.py` y se verificó la copia exacta; inicialmente no se recolectaba porque faltaba `app.datos_iniciales`, bloqueo resuelto al implementar la carga inicial.
 Se creó `app/datos_iniciales.py` con contenido ficticio de Lógica y programación y se conectó al lifespan después de crear las tablas. La carga solo se ejecuta cuando no hay clases. La suite completa pasó (21 pruebas) y `ruff check .` pasó.
 Se registraron en `AGENTS.md` las lecciones aprendidas sobre el entorno Python de Windows, la validación completa con Ruff, dependencias de pruebas de aceptación, copias literales, procesos que bloquean SQLite/puertos y la protección de las pruebas.
 En una revisión anterior de `main` faltaban los modelos SQLModel, la conexión a la base, la API de actividades y la carga inicial; se recrearon y se verificaron con pruebas de CRUD, validación 422, eliminación de preguntas e idempotencia. En ese momento Render aún no exponía `/api/actividades` y la rama local estaba divergida de GitHub.
 Se implementó el ingreso de niños con sesión Starlette, selección de clase/alias/avatar, endpoints de ingreso/sesión/salida y la dependencia `nino_actual`. La suite completa pasa (23 pruebas) y `ruff check .` pasa tras ordenar los imports de seis pruebas de `paquete-taller9`.

 Se integró la pantalla de juego con Misiones e insignias: modelos, carga de misión inicial, progreso e insignias por niño, API `/api/progreso`, validación de respuestas en servidor y registro de intentos en hora de Colombia. Se añadió una migración SQLite/PostgreSQL no destructiva para `actividad.mision_id` y se conectó la interfaz a la API de progreso. Luego se ordenaron únicamente los imports de cinco pruebas de aceptación, sin cambiar sus aserciones. Verificación: `ruff check .` pasa; pasan 23 pruebas del repositorio y 7 pruebas de Misiones.

 Se copiaron literalmente desde el paquete del taller 9 las pruebas de docente y actividades, verificando los SHA-256. Se implementaron autenticación docente con contraseñas PBKDF2, sesiones, protección de las escrituras y respuestas con clave correcta solo para docentes autenticados. Se retiró la configuración obsoleta `ADMIN_API_KEY` y se alinearon las pruebas de seguridad anteriores con el nuevo contrato. Verificación: 47 pruebas pasan y `ruff check .` pasa.

 Se ajustó la ruta de docente al módulo `app/rutas/docente.py` con la etiqueta `Docente`. El ingreso HTML ahora redirige a `/docente/reporte`, y el ciclo de vida crea el usuario inicial `docente` desde `DOCENTE_CONTRASENA` únicamente si aún no existe, aun cuando ya haya datos. Se documentó la variable en `.env.example`, Render y README. Verificación: 47 pruebas, Ruff y comprobación manual de siembra con datos existentes e ingreso HTML pasan.

 Se revisó el estado del repositorio: se abortó el merge pendiente de `main` en `taller-9/juego` y se continuó en `taller-9/docente`, fusionando `main`. Se copiaron de forma literal desde el paquete del taller 9 `test_juego.py`, `test_mecanica_misiones.py` y `test_reporte.py` (verificadas con el hash de git), se restituyó el orden de imports de `test_docente.py` y `test_mecanica_misiones.py` alterado por un `ruff --fix` anterior, se renombró el contrato a `specs/contrato-mecanica.md` y se recuperaron de `taller-8/actividades` `specs/spec.md`, `specs/plan.md`, `specs/respuestas-cliente.md`, `prompts/taller-8-actividades.md` y `tests/aceptacion/test_datos_iniciales.py`. Se implementó el reporte de progreso (actividad 5), se corrigió `URL_PUBLICA`, se reescribió el README y se completó `prompts/taller-9-mvp.md`. Verificación: 76 pruebas y Ruff pasan; prueba de humo de punta a punta con base temporal correcta.
