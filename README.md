# Plataforma lúdica de cursos para niños

## Descripción

Plataforma web lúdica para que estudiantes de básica primaria practiquen el curso **Lógica y programación** fuera del aula y para que el docente consulte su avance. La plataforma aplica la mecánica **Misiones e insignias**: las actividades se agrupan en misiones, una actividad se considera completada cuando el niño obtiene 60 % o más de aciertos en un intento y, al completar todas las actividades de una misión, el niño gana una insignia que no pierde.

Tiene dos roles. El niño entra con el código de su clase, su alias y un avatar, sin correo ni contraseña. El docente entra con usuario y contraseña, gestiona las actividades y consulta el reporte de progreso.

Proyecto desarrollado por Luisa Rossete con FastAPI, SQLModel y Jinja2. Versión 1.0.0.

## Funcionalidades

- **H1. Gestión de actividades:** el docente autenticado crea, modifica y elimina actividades con sus preguntas mediante la API `/api/actividades`; la consulta es pública.
- **H2. Contenido inicial:** con la base de datos vacía, la aplicación carga una clase de ejemplo (código `LOGICA`), 3 niños ficticios, una misión y 3 actividades de 5 preguntas; no repite la carga si ya hay datos.
- **H3. Entrada del niño:** el niño escribe el código de la clase en `/entrar`, elige su alias y uno de los 6 avatares, y la aplicación abre su sesión con una cookie firmada.
- **H4. Resolución de actividades:** en `/juego/{id}` el niño responde una pregunta a la vez, el servidor revisa cada respuesta y muestra «¡Muy bien!» o la respuesta correcta; al terminar se registra el intento con la fecha en hora de Colombia.
- **H5. Misiones e insignias:** `/juego` muestra el progreso de cada misión («2 de 3 actividades») y la insignia ganada; `GET /api/progreso` entrega el mismo estado.
- **H6. Reporte de progreso:** en `/docente/reporte` el docente consulta, por niño, los intentos, las actividades completadas y el tiempo de juego, con filtro por alias; `GET /api/reporte` entrega los mismos datos.

## Requisitos

- Python 3.11 o superior.
- Git.
- Las dependencias de `requirements.txt` (FastAPI, Uvicorn, Jinja2, python-multipart, SQLModel, psycopg e itsdangerous) y, para desarrollo, las de `requirements-dev.txt` (pytest y Ruff).

## Ejecución local

Los comandos siguientes se ejecutan en PowerShell, en la carpeta del repositorio.

1. Crear y activar el entorno virtual:

```powershell
python -m venv .venv
```

```powershell
.venv\Scripts\activate
```

2. Instalar las dependencias:

```powershell
pip install -r requirements-dev.txt
```

3. Definir la clave de las sesiones y la contraseña del docente en la misma terminal donde se iniciará el servidor:

```powershell
$env:SECRET_KEY = "[clave local de desarrollo]"
```

```powershell
$env:DOCENTE_CONTRASENA = "[contraseña del docente]"
```

4. Iniciar el servidor:

```powershell
uvicorn app.main:app --reload
```

La aplicación queda disponible en http://127.0.0.1:8000. El niño entra por http://127.0.0.1:8000/entrar con el código `LOGICA`; el docente entra por http://127.0.0.1:8000/docente/ingreso con el usuario `docente`. La documentación de la API está en http://127.0.0.1:8000/docs.

El docente se crea al iniciar solo si `DOCENTE_CONTRASENA` está definida y aún no existe ningún docente. Si la base local se creó antes de un cambio del modelo o con otra contraseña, se detiene el servidor y se elimina la base antes de iniciarlo de nuevo:

```powershell
Remove-Item plataforma.db
```

## Pruebas

Las pruebas automatizadas, incluidas las de aceptación de `tests/aceptacion`, se ejecutan con pytest:

```powershell
python -m pytest -v
```

El estilo del código se verifica con Ruff:

```powershell
ruff check .
```

## Despliegue

La aplicación se publica en Render con la configuración de `render.yaml`: Render instala `requirements.txt` e inicia `uvicorn app.main:app --host 0.0.0.0 --port $PORT`, y comprueba la salud del servicio en `/salud`. `SECRET_KEY` se genera automáticamente.

La variable `DOCENTE_CONTRASENA` se configura en la pestaña Environment del servicio, con Add Environment Variable y Save Changes, antes del despliegue que debe crear el docente. Su valor no se escribe en el repositorio. Opcionalmente, `DATABASE_URL` puede apuntar a una base PostgreSQL persistente; sin ella se usa SQLite.

El flujo de integración continua de `.github/workflows/ci.yml` se ejecuta en cada pull request y en cada push a `main`: instala las dependencias, ejecuta `ruff check .`, ejecuta `pytest -v` y comprueba que la aplicación responde en `/salud`. Render despliega `main` solo cuando esas verificaciones terminan en verde.

## Dirección pública

https://plataforma-ludica-akfk.onrender.com

## Limitaciones conocidas

- En Render la base de datos es SQLite en un disco temporal. En el plan gratuito ese disco se borra con cada despliegue y al reactivar el servicio después de una suspensión por inactividad; con él se pierden los intentos registrados. Al iniciar de nuevo, la aplicación vuelve a crear el contenido inicial y el docente.
- `GET /api/actividades` es público y muestra las respuestas correctas, porque el contrato de la historia H1 lo mantiene así para la gestión del contenido. La API que usa la pantalla de juego (`/api/actividades/{id}/jugar`) no las incluye.
- Los aciertos de cada intento los envía el navegador al terminar la actividad; el servidor solo comprueba que el valor sea posible (entre 0 y el total de preguntas).
- Sin `SECRET_KEY`, la aplicación usa una clave temporal y las sesiones se pierden cada vez que el servidor se reinicia.
