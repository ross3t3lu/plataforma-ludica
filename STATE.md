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

 Se resolvió el conflicto de fusión pendiente en `POLITICA_IA.md` y se conservó una sola línea de fecha.
 Se registraron en `specs/respuestas-cliente.md` las respuestas comunes, los avatares y las reglas de Misiones e insignias del Anexo A del taller 8.
 Se redactó `specs/spec.md` con seis historias del MVP y se registró el prompt en `prompts/taller-8-actividades.md`.
 Se definieron los modelos SQLModel del MVP, la conexión a la base de datos y el diagrama entidad-relación en `specs/plan.md`.
 Se habilitó `echo=True` en el motor SQL; no fue posible borrar `plataforma.db` ni reiniciar el servidor porque el archivo sigue bloqueado y el puerto 8000 continúa atendiendo solicitudes.
 Se copiaron a `tests/aceptacion/` `conftest.py` y `test_actividades.py` del paquete del taller 8; `test_datos_iniciales.py` no se copió. Antes de implementar la API, las pruebas de actividades dieron 11 fallos esperados y 1 pasada.
 Se implementó la API H1 de actividades con esquemas Pydantic, CRUD de actividades y preguntas, y router registrado en FastAPI. La suite completa pasó (19 pruebas) y `ruff check app` pasó; `ruff check .` conserva un error de orden de imports en `paquete-taller8/tests/aceptacion/test_datos_iniciales.py`, fuera del código modificado.
