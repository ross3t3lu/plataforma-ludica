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
