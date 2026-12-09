"""Reglas de negocio para resolver actividades y guardar intentos."""

from sqlmodel import Session, select

from app.esquemas.juego import IntentoEntrada
from app.modelos import Actividad, Intento, Nino, Pregunta
from app.servicios.fechas import ahora_colombia


def obtener_actividad(sesion: Session, actividad_id: int) -> Actividad | None:
    return sesion.get(Actividad, actividad_id)


def obtener_pregunta(
    sesion: Session, actividad_id: int, pregunta_id: int
) -> Pregunta | None:
    consulta = select(Pregunta).where(
        Pregunta.id == pregunta_id,
        Pregunta.actividad_id == actividad_id,
    )
    return sesion.exec(consulta).first()


def registrar_intento(
    sesion: Session,
    nino: Nino,
    datos: IntentoEntrada,
) -> Intento:
    intento = Intento(
        nino_id=nino.id,
        actividad_id=datos.actividad_id,
        aciertos=datos.aciertos,
        total=datos.total,
        duracion_segundos=datos.duracion_segundos,
        fecha=ahora_colombia(),
    )
    sesion.add(intento)
    sesion.commit()
    sesion.refresh(intento)
    if intento.id is None:
        raise RuntimeError("El intento creado no recibió un identificador.")
    return intento


def calcular_porcentaje(aciertos: int, total: int) -> float:
    return round(aciertos / total * 100, 2)
