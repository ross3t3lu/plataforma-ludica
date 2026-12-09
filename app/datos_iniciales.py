"""Carga el contenido inicial ficticio del curso."""

import os

from sqlmodel import Session, select

from app import proyecto
from app.modelos import Actividad, Clase, Docente, Mision, Nino, Pregunta
from app.servicios.docentes import crear_docente

ACTIVIDADES_INICIALES = [
    (
        "Algoritmos paso a paso",
        "Un algoritmo es una serie ordenada de instrucciones para alcanzar un objetivo. "
        "Estas preguntas practican cómo ordenar instrucciones y seguir comandos.",
        [
            (
                "¿Qué necesita un robot para completar una tarea correctamente?",
                ["instrucciones ordenadas", "instrucciones al azar", "instrucciones escondidas"],
                "instrucciones ordenadas",
            ),
            (
                "El robot mira al norte y ejecuta «avanza, gira a la derecha, avanza». "
                "¿Hacia dónde mira al final?",
                ["norte", "este", "oeste"],
                "este",
            ),
            (
                "Para guardar un libro en una caja y cerrar la tapa, ¿qué debe hacerse primero?",
                ["cerrar la tapa", "colocar el libro", "llevarse la caja"],
                "colocar el libro",
            ),
            (
                "¿Qué comando hace que un robot avance una casilla en una cuadrícula?",
                ["avanza", "gira", "espera"],
                "avanza",
            ),
            (
                "Después de girar a la izquierda, el robot queda mirando al oeste. "
                "¿Hacia dónde miraba antes del giro?",
                ["norte", "sur", "este"],
                "norte",
            ),
        ],
    ),
    (
        "Patrones y secuencias",
        "Un patrón repite elementos siguiendo una regla. Estas preguntas ayudan a "
        "reconocer la regla y anticipar qué elemento sigue.",
        [
            ("¿Qué número sigue: 2, 4, 6, __?", ["7", "8", "10"], "8"),
            (
                "¿Qué figura sigue: círculo, triángulo, círculo, triángulo, __?",
                ["círculo", "cuadrado", "estrella"],
                "círculo",
            ),
            ("¿Qué número sigue: 1, 3, 5, __?", ["6", "7", "9"], "7"),
            (
                "En el patrón rojo, azul, azul, rojo, azul, azul, __, ¿qué color sigue?",
                ["rojo", "azul", "verde"],
                "rojo",
            ),
            (
                "El robot repite «avanza, gira a la derecha»: avanza, gira, avanza, gira, "
                "avanza, __. ¿Qué comando sigue?",
                ["avanza", "gira a la derecha", "espera"],
                "gira a la derecha",
            ),
        ],
    ),
    (
        "Bucles y decisiones",
        "Un bucle repite instrucciones y una decisión permite elegir una acción según "
        "una condición. Estas preguntas practican ambos conceptos.",
        [
            ("Un bucle repite «salta» 4 veces. ¿Cuántas veces salta?", ["3", "4", "5"], "4"),
            (
                "El robot sigue la regla «si hay una pared enfrente, gira; si no, avanza». "
                "Tiene una pared enfrente. ¿Qué hace?",
                ["gira", "avanza", "se detiene para siempre"],
                "gira",
            ),
            (
                "¿Cuál instrucción es un bucle?",
                [
                    "repite «aplaude» 3 veces",
                    "aplaude una vez",
                    "gira a la izquierda una vez",
                ],
                "repite «aplaude» 3 veces",
            ),
            (
                "Regla del semáforo: «si está rojo, parar; si está verde, avanzar». "
                "El semáforo está rojo. ¿Qué debe hacer el robot?",
                ["parar", "avanzar", "saltar"],
                "parar",
            ),
            (
                "Un robot repite «recoge una estrella» hasta que no quede ninguna. "
                "Si hay 3 estrellas, ¿cuántas veces recoge una?",
                ["2", "3", "4"],
                "3",
            ),
        ],
    ),
]


def cargar_docente_inicial(sesion: Session) -> None:
    """Crea el docente inicial solo si se configuró la contraseña y no hay docentes."""
    contrasena = os.getenv("DOCENTE_CONTRASENA")
    if not contrasena or sesion.exec(select(Docente.id)).first() is not None:
        return
    crear_docente(sesion, "docente", contrasena)


def cargar_datos_iniciales(sesion: Session) -> None:
    """Carga una clase, tres niños y tres actividades si aún no hay clases."""
    if sesion.exec(select(Clase)).first() is not None:
        if sesion.exec(select(Mision)).first() is None:
            titulos_iniciales = [titulo for titulo, _, _ in ACTIVIDADES_INICIALES]
            actividades_iniciales = sesion.exec(
                select(Actividad).where(Actividad.titulo.in_(titulos_iniciales))
            ).all()
            if actividades_iniciales:
                mision = Mision(
                    nombre=proyecto.CURSO,
                    historia=(
                        "Completa las actividades de lógica y programación "
                        "para ganar tu insignia."
                    ),
                )
                sesion.add(mision)
                sesion.flush()
                for actividad in actividades_iniciales:
                    actividad.mision_id = mision.id
                    sesion.add(actividad)
                sesion.commit()
        return

    clase = Clase(nombre="Clase de Lógica y programación", codigo="LOGICA")
    sesion.add(clase)
    sesion.flush()

    mision = Mision(
        nombre=proyecto.CURSO,
        historia=(
            "Completa las actividades de lógica y programación para ganar tu insignia."
        ),
    )
    sesion.add(mision)
    sesion.flush()

    for alias, avatar in [
        ("Colibrí curioso", "colibri"),
        ("Tortuga exploradora", "tortuga"),
        ("Delfín veloz", "delfin"),
    ]:
        sesion.add(Nino(alias=alias, avatar=avatar, clase_id=clase.id))

    for orden, (titulo, descripcion, preguntas) in enumerate(
        ACTIVIDADES_INICIALES, start=1
    ):
        sesion.add(
            Actividad(
                titulo=titulo,
                descripcion=descripcion,
                orden=orden,
                mision_id=mision.id,
                preguntas=[
                    Pregunta(
                        enunciado=enunciado,
                        opciones=opciones,
                        respuesta_correcta=respuesta_correcta,
                    )
                    for enunciado, opciones, respuesta_correcta in preguntas
                ],
            )
        )

    sesion.commit()
