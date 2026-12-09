"""Reglas de progreso e insignias de la mecánica Misiones e insignias."""

from sqlalchemy import func
from sqlmodel import Session, select

from app.modelos import Actividad, InsigniaGanada, Intento, Mision


def progreso_mision(sesion: Session, nino_id: int, mision_id: int) -> tuple[int, int]:
    total = sesion.exec(
        select(func.count(Actividad.id)).where(Actividad.mision_id == mision_id)
    ).one()
    completadas = sesion.exec(
        select(Actividad.id)
        .join(Intento, Intento.actividad_id == Actividad.id)
        .where(
            Actividad.mision_id == mision_id,
            Intento.nino_id == nino_id,
            Intento.total > 0,
            Intento.aciertos * 100 >= Intento.total * 60,
        )
        .distinct()
    ).all()
    return len(completadas), total


def insignias(sesion: Session, nino_id: int) -> list[int]:
    consulta = (
        select(InsigniaGanada.mision_id)
        .where(InsigniaGanada.nino_id == nino_id)
        .order_by(InsigniaGanada.mision_id)
    )
    return list(sesion.exec(consulta).all())


def otorgar_insignias(sesion: Session, nino_id: int) -> list[int]:
    ya_ganadas = set(insignias(sesion, nino_id))
    nuevas: list[int] = []

    misiones = sesion.exec(select(Mision).order_by(Mision.id)).all()
    for mision in misiones:
        if mision.id is None or mision.id in ya_ganadas:
            continue
        completadas, total = progreso_mision(sesion, nino_id, mision.id)
        if total > 0 and completadas == total:
            sesion.add(InsigniaGanada(nino_id=nino_id, mision_id=mision.id))
            nuevas.append(mision.id)

    if nuevas:
        sesion.commit()
    return nuevas


def al_registrar_intento(sesion: Session, nino_id: int) -> None:
    otorgar_insignias(sesion, nino_id)


def progreso(sesion: Session, nino_id: int) -> dict[str, list[dict[str, int | str | bool]]]:
    misiones = sesion.exec(select(Mision).order_by(Mision.id)).all()
    ids_insignias = set(insignias(sesion, nino_id))
    resultado = []
    for mision in misiones:
        if mision.id is None:
            continue
        completadas, total = progreso_mision(sesion, nino_id, mision.id)
        resultado.append(
            {
                "id": mision.id,
                "nombre": mision.nombre,
                "completadas": completadas,
                "total": total,
                "insignia": mision.id in ids_insignias,
            }
        )
    return {"misiones": resultado}
