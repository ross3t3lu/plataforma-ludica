# Paquete del taller 8

Archivos de apoyo para la guía del taller 8. Se copian al repositorio plataforma-ludica en el momento que indica la guía, no antes.

| Archivo del paquete | Destino en el repositorio | Cuándo se copia |
| --- | --- | --- |
| specs/respuestas-cliente/respuestas-cliente-[mecánica].md | specs/respuestas-cliente.md | Actividad 1, paso 2. Se copia solo el archivo de la mecánica propia y se renombra como respuestas-cliente.md |
| tests/aceptacion/conftest.py | tests/aceptacion/conftest.py | Actividad 3, paso 1 |
| tests/aceptacion/test_actividades.py | tests/aceptacion/test_actividades.py | Actividad 3, paso 1 |
| tests/aceptacion/test_datos_iniciales.py | tests/aceptacion/test_datos_iniciales.py | Actividad 5, paso 1 |
| prompts-taller-8.md | No se copia | Se consulta para copiar los prompts sin errores de formato |

Reglas:

- Los archivos de tests/aceptacion no se modifican: son el contrato que el código debe cumplir.
- No se copian los archivos de las otras mecánicas.
- Todo lo demás (modelos, app/db.py, servicios, rutas y carga inicial) se construye con el agente, según la guía.
