
# AGENTS.md

Instrucciones para agentes OpenCode en este repositorio. Léalo antes de cambiar código.

## Proyecto
Plataforma web lúdica de cursos para niños con FastAPI. Curso: Lógica y programación; mecánica: Misiones e insignias. Roles: docente y niño; el niño entra con código de clase y avatar, sin correo. Los datos del proyecto viven en `app/proyecto.py`.

## Stack y estructura
- Python >=3.11, FastAPI, Jinja2 y SQLModel.
- SQLite en desarrollo y PostgreSQL al publicar.
- Entrada principal: `app/main.py`.
- Rutas HTML: `app/rutas/paginas.py`; API: `app/rutas/api.py`.
- Reglas de negocio: `app/servicios/`; modelos: `app/modelos/`.
- Plantillas y archivos estáticos: `app/templates/` y `app/static/`.
- Pruebas: `tests/`; aceptación: `tests/aceptacion/`.

## Comandos
- Instalar: `python -m pip install -r requirements-dev.txt`.
- Ejecutar: `uvicorn app.main:app --reload`.
- Pruebas: `python -m pytest -v`.
- Estilo: `ruff check .`.
- PDF: `python entregar.py N`.
- Salud: abrir `http://127.0.0.1:8000/salud`.

## Reglas de trabajo
- Escriba en español y use nombres claros.
- Haga cambios pequeños y pruebe antes de entregar.
- Lea `STATE.md` al iniciar y actualícelo al cerrar la sesión.

## Qué no hacer
- No escriba claves ni contraseñas en el código; use variables de entorno.
- No instale dependencias sin verificar que existen en PyPI.
- No modifique ni borre pruebas para que pasen.
- No use datos personales reales en pruebas ni ejemplos.
- No suba archivos `.env` ni contraseñas al repositorio.
- No hacer commit ni push: los hace el desarrollador.
## Lecciones aprendidas
- **Alias de Python en Windows:** `python` puede apuntar a Microsoft Store y `ruff` no estar en el PATH global. Primero usar las herramientas del entorno del repositorio (`.venv\Scripts\python.exe` y `.venv\Scripts\ruff.exe`) antes de considerar instalar nada.
- **Ruff parcial no equivale a Ruff completo:** `ruff check app` pasó, pero `ruff check .` encontró imports desordenados en `paquete-taller8/tests/aceptacion/test_datos_iniciales.py`. Ejecutar el comando completo al validar y corregir el orden de imports, sin debilitar ni borrar pruebas.
- **Prueba copiada con dependencia de producción ausente:** `tests/aceptacion/test_datos_iniciales.py` no se podía recolectar hasta crear `app.datos_iniciales`. Después de incorporar una prueba de aceptación, correr la suite completa y resolver el módulo o comportamiento que falte antes de dar el trabajo por terminado.
- **Copiar archivos de prueba:** recrear el archivo manualmente con un parche produjo diferencias respecto al original. Para copiarlo, usar una copia literal y verificar origen y destino (por ejemplo, con SHA-256); no alterar sus aserciones.
- **SQLite o puerto ocupados:** `plataforma.db` y el puerto 8000 estuvieron bloqueados por procesos activos. Antes de reemplazar la base o reiniciar el servidor, identificar y detener de forma segura el proceso que los mantiene abiertos; no borrar archivos bloqueados ni iniciar otro servidor a ciegas.
- **Pruebas como contrato:** no cambiar ni eliminar pruebas para hacerlas pasar. Si una tarea autoriza explícitamente copiar una prueba o ajustar solo su estilo, limitar el cambio a eso y conservar intacto su comportamiento.
- **Taller 9 — sesiones independientes y reporte docente:** las cookies separan a niño y docente. Probar el flujo en una ventana normal y una privada permite verificar sin interferencias; las rutas de reporte deben recibir `DocenteDep`/`docente_actual`, no depender de la sesión de niño. El filtro debe ser insensible a mayúsculas y el API conserva segundos, dejando la conversión a minutos para la plantilla.
- **Ruff --fix sobre pruebas antes de crear el módulo:** ejecutar `ruff check --fix` sobre `tests/` cuando `app/servicios/docentes.py` o `app/servicios/mecanica.py` aún no existían hizo que Ruff los tratara como terceros y reordenara los imports; al crear los módulos, Ruff marcó I001. Nunca ejecutar `ruff --fix` sobre `tests/`; el I001 previo a crear el módulo es esperado y desaparece solo.
- **Fechas:** los campos datetime se declaran con `sa_column=Column(DateTime)` y se guardan en hora de Colombia con `ahora_colombia()`, porque SQLModel rechaza fechas sin zona horaria en otras columnas.
- **Una rama por actividad, siempre desde main actualizada:** la rama `taller-9/juego` se creó antes de fusionar la entrada del niño y luego chocó con `main` en seis archivos. Antes de crear la rama de una actividad, fusionar el pull request anterior y ejecutar `git switch main` y `git pull`.
- **Archivos del contrato en su lugar exacto:** el contrato de la mecánica va en `specs/contrato-mecanica.md`, el reporte en `app/servicios/reporte.py` y `app/templates/reporte.html`. Usar las rutas que indica la guía, no nombres parecidos.
- **No perder trabajo entre ramas:** `specs/spec.md`, `specs/plan.md` y `specs/respuestas-cliente.md` del taller 8 quedaron solo en `taller-8/actividades` y nunca llegaron a `main`. Revisar con `git diff main <rama> --stat` que cada rama se haya integrado antes de abandonarla.
## Convenciones
- Al iniciar cada sesión, leer STATE.md.
