# Plataforma lúdica de cursos para niños

Prototipo de una plataforma web lúdica de cursos para niños, desarrollado con FastAPI.

- **Aprendiz:** Luisa Rossete
- **Curso y mecánica:** Lógica y programación
- **Aplicación publicada:** [Misiones e insignias](https://plataforma-ludica-abcd.onrender.com)

## Ejecutar en su equipo

En Windows:

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements-dev.txt
uvicorn app.main:app --reload
```

En Linux o macOS, cree el entorno con `python3 -m venv .venv` y actívelo con `source .venv/bin/activate`.

Abra http://127.0.0.1:8000 en el navegador. La documentación de la API está en http://127.0.0.1:8000/docs.

En Render, configure `DATABASE_URL` con la URL de una base de datos PostgreSQL persistente. Configure también `ADMIN_API_KEY` con una clave secreta para autorizar las operaciones de creación, edición y eliminación de actividades. Ambas variables se guardan en la configuración de Render, no en el repositorio. Si no se configura `DATABASE_URL`, la aplicación usa SQLite local, cuyos datos pueden perderse al reiniciar o volver a desplegar.

## Verificar

```bash
pytest -v
ruff check .
```

## Estructura

| Carpeta o archivo | Contenido |
| --- | --- |
| `app/` | Aplicación FastAPI: rutas, servicios, modelos, plantillas y archivos estáticos |
| `app/proyecto.py` | Datos de identificación del proyecto |
| `tests/` | Pruebas automatizadas |
| `specs/` | Especificación, flujo de usuario, plan técnico, tareas y decisiones |
| `prompts/` | Prompts versionados |
| `entregas/` | Respuestas semanales; `entregar.py` genera el PDF |
| `AGENTS.md` | Contexto del proyecto para los agentes de IA |
| `STATE.md` | Estado, decisiones y siguiente paso |
| `render.yaml` | Configuración del despliegue en Render |

## Licencia

MIT. Consulte el archivo LICENSE.

## Aplicacion Publicada 
"https://plataforma-ludica-akfk.onrender.com"

## Objetivo
Agregar el endpoint GET /api/version con su prueba.
## Herramienta y modelo
Copilot, modelo Auto.
## Prompt
Lee AGENTS.md. Agrega el endpoint GET /api/version...
## Resultado
El agente modificó los dos archivos del plan. Las 7 pruebas pasan.

