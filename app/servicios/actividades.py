"""Operaciones de negocio para gestionar actividades y sus preguntas."""

from sqlalchemy.orm import selectinload
from sqlmodel import Session, select

from app.esquemas.actividades import ActividadEntrada
from app.modelos import Actividad, Pregunta


def listar_actividades(sesion: Session) -> list[Actividad]:
    consulta = (
        select(Actividad)
        .options(selectinload(Actividad.preguntas))
        .order_by(Actividad.orden)
    )
    return list(sesion.exec(consulta).all())


def obtener_actividad(sesion: Session, actividad_id: int) -> Actividad | None:
    consulta = (
        select(Actividad)
        .where(Actividad.id == actividad_id)
        .options(selectinload(Actividad.preguntas))
    )
    return sesion.exec(consulta).first()


def crear_actividad(sesion: Session, datos: ActividadEntrada) -> Actividad:
    actividad = Actividad(
        titulo=datos.titulo,
        descripcion=datos.descripcion,
        orden=datos.orden,
        preguntas=[
            Pregunta(
                enunciado=pregunta.enunciado,
                opciones=pregunta.opciones,
                respuesta_correcta=pregunta.respuesta_correcta,
            )
            for pregunta in datos.preguntas
        ],
    )
    sesion.add(actividad)
    sesion.commit()
    sesion.refresh(actividad)
    if actividad.id is None:
        raise RuntimeError("La actividad creada no recibió un identificador.")
    creada = obtener_actividad(sesion, actividad.id)
    if creada is None:
        raise RuntimeError("No se pudo recuperar la actividad creada.")
    return creada


def actualizar_actividad(
    sesion: Session, actividad_id: int, datos: ActividadEntrada
) -> Actividad | None:
    actividad = obtener_actividad(sesion, actividad_id)
    if actividad is None:
        return None

    actividad.titulo = datos.titulo
    actividad.descripcion = datos.descripcion
    actividad.orden = datos.orden

    for pregunta in actividad.preguntas:
        sesion.delete(pregunta)
    actividad.preguntas = [
        Pregunta(
            enunciado=pregunta.enunciado,
            opciones=pregunta.opciones,
            respuesta_correcta=pregunta.respuesta_correcta,
        )
        for pregunta in datos.preguntas
    ]

    sesion.add(actividad)
    sesion.commit()
    if actividad.id is None:
        raise RuntimeError("La actividad actualizada no tiene identificador.")
    actualizada = obtener_actividad(sesion, actividad.id)
    if actualizada is None:
        raise RuntimeError("No se pudo recuperar la actividad actualizada.")
    return actualizada


def eliminar_actividad(sesion: Session, actividad_id: int) -> bool:
    actividad = obtener_actividad(sesion, actividad_id)
    if actividad is None:
        return False

    for pregunta in actividad.preguntas:
        sesion.delete(pregunta)
    sesion.delete(actividad)
    sesion.commit()
    return True
