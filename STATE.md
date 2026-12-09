# STATE.md

Estado del proyecto. Léalo al iniciar cada sesión de trabajo y actualícelo al cerrarla.

## Estado actual

Plantilla creada y desplegada. Página de inicio "https://plataforma-ludica-abcd.onrender.com"
, /salud y /docs en funcionamiento.
 Se agregó GET /api/version; devuelve la versión configurada en `app/proyecto.py` y cuenta con una prueba automatizada.

 ## Decisiones

 | Fecha | Decisión | Motivo |
 | 16 | Despliegue en Render vía Blueprint | Automatizar la integración continua desde GitHub  |
 | 16 | Reestructuración a la raíz | Permitir que Render detecte correctamente el build
 |
 | 2026-11-10 | Exponer GET /api/version con respuesta `{"version": ...}` | Consultar la versión de forma independiente, usando `proyecto.VERSION` como fuente única y validando el contrato con una prueba. |

 ## Siguiente paso

 Desplegar esta versión y comprobar GET /api/version en el entorno público.
## Cierre de sesión
 Se implementó el ingreso por `/entrar`, la selección de clase, niño y avatar, y el juego con APIs protegidas por sesión, retroalimentación por respuesta y registro de intentos con hora de Colombia. La suite completa pasa (28 pruebas) con las fixtures en `tests/aceptacion/conftest.py`.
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
