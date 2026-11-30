# Taller 8: especificación, modelo de datos y actividades

Curso: Lógica y programación (pendiente de confirmar por contradicción en
`AGENTS.md`). Mecánica: Misiones e insignias.

## Especificación

**Objetivo:** redactar `specs/spec.md` con las seis historias del MVP.

**Herramienta y modelo:** Copilot SDK en VS Code, gpt-6-luna.

**Prompt:**

```text
## Rol
Actúa como analista de requisitos de software.

## Objetivo
Redactar en specs/spec.md la especificación del MVP de la plataforma, con la estructura que ya tiene ese archivo.

## Contexto
Lee AGENTS.md, specs/encargo.md, specs/ficha-mecanica.md, specs/dudas-encargo.md y specs/respuestas-cliente.md. Cuando una respuesta del cliente contradiga un supuesto de dudas-encargo.md, prevalece la respuesta del cliente.

## Restricciones
- Incluye exactamente estas seis historias de usuario:
  H1. El docente gestiona las actividades del curso.
  H2. La plataforma inicia con contenido del curso.
  H3. El niño entra con el código de la clase, su alias y un avatar.
  H4. El niño resuelve una actividad y sabe de inmediato si acertó.
  H5. La plataforma aplica la regla de la mecánica.
  H6. El docente consulta el progreso de cada niño.
- Cada historia tiene al menos dos criterios Dado/Cuando/Entonces, con los valores exactos de specs/respuestas-cliente.md.
- Todas las actividades son preguntas con 3 o 4 opciones y una respuesta correcta. Los demás tipos de actividad del encargo van en la sección Fuera de alcance.
- Las dudas que no responde el cliente van en Dudas abiertas, con el supuesto de dudas-encargo.md.
- No agregues funcionalidades que no estén en los documentos.
- En la tabla de Dudas abiertas, la columna Respuesta del cliente se renombra como Supuesto, porque esas dudas no tienen respuesta del cliente.
- Modifica solo specs/spec.md.

## Formato de salida
Antes de escribir, muestra la lista de historias con sus criterios resumidos en una línea cada uno y espera mi aprobación.

## Ejemplo
aqui es lo del anexo que me corresponda

## Criterio de éxito
Las seis historias tienen al menos dos criterios cada una y ningún criterio usa términos vagos como rápido, fácil o adecuado.
```

**Aclaración del usuario aplicada:** la mecánica propia del Anexo A es A.3
Misiones e insignias:

- Una misión agrupa 3 o más actividades y tiene un nombre y una historia corta.
- Una actividad cuenta como completada cuando el niño obtiene 60 % o más en un intento.
- El progreso de la misión es el número de actividades completadas sobre el total de actividades de la misión.
- La insignia se gana al completar todas las actividades de la misión. Se gana una sola vez y no se pierde.

**Resultado:** se redactó `specs/spec.md` con las seis historias solicitadas,
criterios de aceptación, requisitos funcionales y no funcionales, casos límite,
fuera de alcance y criterios de terminado. Las dudas sin respuesta se dejaron
como “No definido en los documentos”. El usuario aprobó el plan antes de
redactar. `git diff --check` pasó; no se ejecutaron pruebas por ser un cambio
documental.

## Modelo de datos

**Objetivo:** implementar las tablas del MVP, la conexión con la base de datos,
su creación al iniciar la aplicación y el diagrama entidad-relación.

**Prompt:**

```text
## Rol
Actúa como desarrollador backend con experiencia en FastAPI y SQLModel.

## Objetivo
Crear el modelo de datos del MVP y la conexión con la base de datos:
1. En app/modelos/__init__.py, los modelos de tabla Clase, Nino, Actividad, Pregunta e Intento, con los campos del contrato.
2. En app/db.py, la variable motor, la función crear_tablas() y la dependencia obtener_sesion(), que entrega una sesión por petición.
3. En app/main.py, un ciclo de vida (lifespan) que llame a crear_tablas() al iniciar la aplicación.
4. En specs/plan.md, el diagrama entidad-relación en Mermaid, dentro de la sección Modelo de datos.

## Contexto
Lee AGENTS.md, specs/spec.md, specs/plan.md y app/main.py.
Contrato de datos:
- Clase: id, nombre, codigo (texto de 6 caracteres, único).
- Nino: id, alias, avatar, clase_id (clave foránea a Clase).
- Actividad: id, titulo, descripcion (texto opcional, vacío por defecto), orden (entero).
- Pregunta: id, enunciado, opciones (lista de textos), respuesta_correcta, actividad_id (clave foránea a Actividad).
- Intento: id, nino_id, actividad_id, aciertos, total, duracion_segundos, fecha (fecha y hora).

## Restricciones
- Usa exactamente los nombres de clases y campos del contrato.
- Guarda opciones en una columna JSON.
- La URL de la base de datos se lee de la variable de entorno DATABASE_URL, con el valor por defecto sqlite:///./plataforma.db.
- No agregues dependencias: sqlmodel ya está en requirements.txt.
- No crees endpoints ni modifiques las pruebas.

## Formato de salida
Antes de escribir código, muestra el plan con las rutas completas de los archivos y espera mi aprobación.

## Ejemplo
Pregunta(enunciado="¿Qué instrumento se toca soplando?", opciones=["Guitarra", "Flauta", "Maracas"], respuesta_correcta="Flauta", actividad_id=1)

## Criterio de éxito
python -m pytest -v pasa todas las pruebas existentes, ruff check . no reporta errores y el comando python -c "import app.main" termina sin errores.
```

**Resultado:** se definieron las cinco tablas SQLModel con sus claves foráneas
y `opciones` en JSON; se configuraron `motor`, `crear_tablas()` y
`obtener_sesion()`; el lifespan crea las tablas y `specs/plan.md` contiene el
diagrama ER. Se habilitó `echo=True` para mostrar el SQL emitido por el ORM.

## API de actividades

**Objetivo:** implementar la API de la historia H1 para crear, listar,
consultar, actualizar y eliminar actividades junto con sus preguntas.

**Contrato:** `GET /api/actividades` devuelve la lista ordenada por `orden`;
`POST /api/actividades` crea una actividad y sus preguntas; las rutas por id
consultan, reemplazan o eliminan la actividad y sus preguntas. Las operaciones
devuelven 404 si no existe el id y 422 ante títulos vacíos, menos de cinco
preguntas, opciones fuera del rango de tres a cuatro o respuestas correctas
que no estén entre las opciones.

**Restricciones de implementación:** la lógica de negocio va en
`app/servicios/actividades.py`; las rutas, en `app/rutas/actividades.py`, con
`tags=["Actividades"]` y la sesión declarada con
`Annotated[Session, Depends(obtener_sesion)]`. Las validaciones se declaran en
esquemas Pydantic y el router se registra en `app/main.py`. No modificar las
pruebas ni agregar dependencias.

**Resultado:** se añadieron los esquemas, el servicio CRUD y las rutas de
actividades, y se registró el router en FastAPI. Se corrigió también el orden
de imports señalado por Ruff en
`paquete-taller8/tests/aceptacion/test_datos_iniciales.py`. Verificación:
`python -m pytest -v` pasó las 19 pruebas y `ruff check .` pasó.

## Contenido inicial

**Objetivo:** crear `app/datos_iniciales.py` con
`cargar_datos_iniciales(sesion)` y ejecutarla desde el lifespan después de
crear las tablas.

**Contenido aprobado:** tres actividades de Lógica y programación para niños
de 6 a 10 años: «Algoritmos paso a paso», «Patrones y secuencias» y «Bucles y
decisiones». Cada una tiene descripción y cinco preguntas con tres opciones y
una respuesta correcta. La clase de ejemplo tiene un código de seis caracteres
y tres niños ficticios identificados con alias de animales y avatares permitidos.

**Restricciones:** cargar los datos solo si no existe ninguna clase, para evitar
duplicados; no modificar pruebas ni agregar dependencias.

**Resultado:** la carga inicial crea la clase, los tres niños, las actividades
y sus preguntas. `python -m pytest -v` pasó las 21 pruebas y `ruff check .`
pasó.
