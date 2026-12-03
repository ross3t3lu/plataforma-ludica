# Paquete del taller 9

Este paquete acompaña la guía del taller 9. Se descomprime fuera del repositorio, por ejemplo en la carpeta Descargas, y sus archivos se copian al repositorio plataforma-ludica solo en el paso de la guía que lo indica, nunca todos a la vez. Una prueba copiada antes de tiempo deja en rojo el hook de pre-commit y bloquea los commits de la actividad en curso.

Los archivos de tests/aceptacion son el contrato que el código debe cumplir: se copian completos y no se modifican.

| Archivo del paquete | Destino en el repositorio | Cuándo se copia |
|---|---|---|
| app/static/avatares (6 archivos .svg) | app/static/avatares | Actividad 1, paso 3 |
| tests/aceptacion/conftest.py | tests/aceptacion/conftest.py (reemplaza el del taller 8) | Actividad 1, paso 3 |
| tests/aceptacion/test_ingreso_nino.py | tests/aceptacion | Actividad 1, paso 3 |
| tests/aceptacion/test_juego.py | tests/aceptacion | Actividad 2, paso 2 |
| specs/contratos-mecanica/contrato-[mecánica].md, solo el propio | specs/contrato-mecanica.md | Actividad 3, paso 2 |
| specs/respuestas-cliente/respuestas-cliente-memoria-parejas.md, solo para Memoria de parejas | specs/respuestas-cliente.md (reemplaza el del taller 8) | Actividad 3, paso 2 |
| tests/aceptacion/test_mecanica_[mecánica].py, solo el propio | tests/aceptacion | Actividad 3, paso 3 |
| tests/aceptacion/test_docente.py | tests/aceptacion | Actividad 4, paso 2 |
| tests/aceptacion/test_actividades.py | tests/aceptacion/test_actividades.py (reemplaza el del taller 8) | Actividad 4, paso 2 |
| tests/aceptacion/test_reporte.py | tests/aceptacion | Actividad 5, paso 2 |
| prompts-taller-9.md | No se copia | Cuando se necesite un prompt de la guía |

Correspondencia entre la mecánica y sus archivos:

| Mecánica | Contrato | Prueba |
|---|---|---|
| Niveles | contrato-niveles.md | test_mecanica_niveles.py |
| Estrellas | contrato-estrellas.md | test_mecanica_estrellas.py |
| Misiones e insignias | contrato-misiones.md | test_mecanica_misiones.py |
| Memoria de parejas | contrato-memoria.md | test_mecanica_memoria.py |
| Racha diaria | contrato-racha.md | test_mecanica_racha.py |
