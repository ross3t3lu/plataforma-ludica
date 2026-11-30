# Especificación del MVP

## Contexto

Una institución de educación básica primaria busca que sus estudiantes
practiquen fuera del aula de forma lúdica y que los docentes puedan consultar
su avance. La plataforma tiene dos roles: docente y niño. El niño entra con el
código de su clase, un alias y un avatar, sin correo ni contraseña. La mecánica
definida por la respuesta del cliente es Misiones e insignias. El nombre del
curso queda pendiente de aclaración porque los documentos se contradicen.

## Historias de usuario

### H1. El docente gestiona las actividades del curso

Como docente, quiero organizar las actividades de mi curso en misiones, para
gestionar el aprendizaje de mi clase.

**Criterios de aceptación**

- Dado que el docente crea una clase, cuando termina de crearla, entonces la
  plataforma le entrega un código de clase para compartir con sus estudiantes.
- Dado que el docente organiza el curso, cuando define una misión, entonces
  esta tiene un nombre, una historia corta y al menos 3 actividades; cada
  actividad contiene al menos 5 preguntas, cada una con un enunciado, de 3 a 4
  opciones y una sola respuesta correcta.

### H2. La plataforma inicia con contenido del curso

Como docente, quiero que la plataforma cargue contenido de ejemplo cuando no
hay datos, para disponer de un curso inicial.

**Criterios de aceptación**

- Dado que la base de datos está vacía, cuando inicia la aplicación, entonces
  carga una clase de ejemplo, 3 niños ficticios y 3 actividades del curso con
  5 preguntas cada una.
- Dado que la base de datos ya contiene datos, cuando inicia la aplicación,
  entonces no vuelve a insertar el contenido inicial.

### H3. El niño entra con el código de la clase, su alias y un avatar

Como niño, quiero entrar con el código de mi clase, mi alias y un avatar, para
acceder a las actividades sin correo ni contraseña.

**Criterios de aceptación**

- Dado que el niño escribe el código de una clase, cuando elige su alias,
  entonces puede seleccionarlo de la lista de niños de esa clase.
- Dado que el niño elige su avatar, cuando confirma su selección, entonces el
  valor guardado es uno de estos seis: `colibri`, `tortuga`, `delfin`,
  `jaguar`, `buho` o `rana`.

### H4. El niño resuelve una actividad y sabe de inmediato si acertó

Como niño, quiero saber si acerté al responder, para recibir retroalimentación
durante la actividad.

**Criterios de aceptación**

- Dado que el niño responde una pregunta con una de sus 3 o 4 opciones,
  cuando envía la respuesta, entonces ve si coincide con la única respuesta
  correcta antes de continuar; si acierta, ve un mensaje de ánimo.
- Dado que el niño termina una actividad completa, cuando se registra el
  intento, entonces se guardan los aciertos, el total de preguntas, la duración
  en segundos y la fecha.

### H5. La plataforma aplica la regla de Misiones e insignias

Como niño, quiero avanzar por misiones y ganar insignias, para ver mi progreso
en el curso.

**Criterios de aceptación**

- Dado un intento de una actividad, cuando se calcula el porcentaje de
  aciertos como aciertos dividido por el total de preguntas y multiplicado por
  100, entonces la actividad cuenta como completada si obtiene 60 % o más.
- Dada una misión, cuando se calcula su progreso, entonces se muestra el
  número de actividades completadas sobre el total de actividades; al completar
  todas, el niño gana una insignia una sola vez y no la pierde. La siguiente
  misión se desbloquea al completar la anterior y, al ganar una insignia, se
  muestra una celebración en pantalla.

### H6. El docente consulta el progreso de cada niño

Como docente, quiero consultar el progreso de cada niño de mi clase, para saber
qué misiones completó y qué insignias ganó.

**Criterios de aceptación**

- Dado que hay niños e intentos registrados en una clase, cuando el docente
  consulta el progreso, entonces puede ver por niño las misiones completadas y
  las insignias ganadas.
- Dado que existen intentos registrados, cuando el docente consulta las
  métricas, entonces el tiempo de juego es la suma de la duración de los
  intentos y las actividades completadas se cuentan sin repetir.

## Requisitos funcionales

| Código | Requisito | Historia |
| --- | --- | --- |
| RF1 | El docente crea una clase, recibe un código y organiza las actividades en misiones. | H1 |
| RF2 | Cada misión tiene un nombre, una historia corta y al menos 3 actividades; cada actividad tiene al menos 5 preguntas con 3 o 4 opciones y una única respuesta correcta. | H1, H4 |
| RF3 | Si la base de datos está vacía, la plataforma carga una clase, 3 niños ficticios y 3 actividades de 5 preguntas; no vuelve a cargarlos si ya hay datos. | H2 |
| RF4 | El niño entra con el código de clase, elige un alias de esa clase y uno de los 6 avatares permitidos. | H3 |
| RF5 | Al terminar una actividad completa, la plataforma registra los aciertos, el total de preguntas, la duración en segundos y la fecha. | H4 |
| RF6 | La plataforma calcula el porcentaje de aciertos, marca como completada una actividad con 60 % o más, calcula el progreso de la misión y entrega una insignia al completar todas sus actividades. | H5 |
| RF7 | La plataforma permite al docente consultar por niño las misiones completadas, las insignias ganadas, el tiempo de juego y las actividades completadas sin repetir. | H6 |

## Requisitos no funcionales

| Código | Requisito | Cómo se verifica |
| --- | --- | --- |
| RNF1 | La entrada del niño no solicita correo, contraseña ni datos personales. | Revisar los campos requeridos en el flujo de entrada del niño. |
| RNF2 | La plataforma funciona en navegadores de computadores y tabletas del colegio y está disponible por internet para el uso desde casa. | Probar el acceso en esos dispositivos y desde la dirección pública. |
| RNF3 | La interfaz y el código del proyecto están en español. | Revisar la interfaz y los archivos del proyecto. |

## Casos límite

- Si la base de datos no está vacía, la carga inicial no agrega otra clase,
  niños ni actividades de ejemplo.
- Un resultado inferior a 60 % no completa la actividad; un resultado de 60 %
  o superior sí la completa.
- Una misión sin todas sus actividades completadas no entrega la insignia.
- Completar de nuevo una misión no entrega una segunda insignia, y una insignia
  ganada no se pierde.

## Fuera de alcance

- Actividades que no sean preguntas con 3 o 4 opciones y una sola respuesta
  correcta.
- El acceso del niño mediante correo o contraseña.
- Reglas de juego distintas a las de Misiones e insignias definidas en las
  respuestas del cliente.

## Criterios de terminado

- Están documentadas exactamente las seis historias H1 a H6, cada una con al
  menos dos criterios verificables en formato Dado/Cuando/Entonces.
- Los criterios usan los valores de `specs/respuestas-cliente.md`, incluida la
  regla de 60 %, la composición de las misiones y los seis avatares.
- Los requisitos funcionales y no funcionales se pueden comprobar con los
  criterios indicados.
- Los casos no resueltos se mantienen en Dudas abiertas y no se convierten en
  funcionalidades asumidas.

## Dudas abiertas

| Duda | Supuesto |
| --- | --- |
| ¿El curso es Ciencias o Lógica y programación? | No definido en los documentos; confirmar el curso porque la documentación se contradice. |
| ¿Los niños usan la plataforma en el colegio, en casa o en ambos lugares? | No definido en los documentos. |
| ¿Qué edades o grados abarca exactamente “básica primaria”? | No definido en los documentos. |
| ¿Qué datos pide el docente para registrarse y quién verifica que sea docente? | No definido en los documentos. |
| ¿Qué formato y longitud tiene el código de clase, cuánto dura y se puede cambiar? | No definido en los documentos. |
| Si dos niños de la misma clase eligen el mismo avatar, ¿cómo se los distingue? | No definido en los documentos. |
| Si el niño vuelve otro día, ¿cómo recupera su progreso sin correo ni contraseña? | No definido en los documentos. |
| ¿Cómo identifica el docente a cada niño sin pedirle datos personales? | No definido en los documentos. |
| ¿Qué ocurre si el niño abandona una misión o actividad a la mitad? | No definido en los documentos. |
| ¿Qué ocurre si el niño responde incorrectamente: recibe una pista, puede reintentar o pierde algo? | No definido en los documentos. |
| ¿Quién crea el contenido de las actividades: el docente o la plataforma? | No definido en los documentos. |
| ¿Las insignias son iguales para todas las clases o las define cada docente? | No definido en los documentos. |
| Al repetir una actividad o misión completada, ¿qué intentos y resultados se registran, además de no volver a ganar la insignia? | No definido en los documentos. |
| ¿Puede el docente desbloquear una misión para un niño en particular aunque haya un orden establecido? | No definido en los documentos. |
| ¿Qué ocurre con el progreso y la insignia si se modifica o elimina una misión ya completada? | No definido en los documentos. |
| ¿La plataforma admite un solo curso o varios cursos? | No definido en los documentos. |
| ¿Un docente puede tener varias clases y un niño pertenecer a varias clases? | No definido en los documentos. |
| ¿Qué criterios concretos determinan que la plataforma sea usable para niños pequeños? | No definido en los documentos. |
| ¿El niño puede ver las insignias de sus compañeros o existe una tabla de posiciones? | No definido en los documentos. |
| ¿Qué forma tiene la celebración al ganar una insignia y puede desactivarse? | No definido en los documentos. |
| ¿Cuál es la fecha de entrega y quién acepta el prototipo? | No definido en los documentos. |
| ¿Qué impide que alguien ajeno a la clase entre si obtiene el código? ¿Puede el docente retirar a un niño de la clase? | No definido en los documentos. |
| ¿Hay un máximo de actividades por misión? La respuesta del cliente solo fija un mínimo de 3. | No definido en los documentos. |
| ¿En qué formato se muestra al docente el progreso de cada niño? | No definido en los documentos. |
| ¿La plataforma debe avisar al docente qué niños van atrasados? | No definido en los documentos. |
| ¿La colección del niño muestra solo las insignias ganadas o también las que faltan? | No definido en los documentos. |
| ¿Qué navegadores y tamaños de pantalla se soportan, y debe funcionar sin conexión? | No definido en los documentos. |
| ¿Cuántos niños pueden usar la plataforma al mismo tiempo sin que se vuelva lenta? | No definido en los documentos. |
| ¿El niño puede cambiar su avatar después de entrar y qué ocurre con su progreso si lo cambia? | No definido en los documentos. |
