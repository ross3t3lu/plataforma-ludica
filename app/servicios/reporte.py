"""Consulta del reporte de progreso de los niños para el docente."""

from sqlmodel import Session, select

from app.modelos import Intento, Nino


def reporte_progreso(sesion: Session, alias: str | None = None) -> list[dict]:
    """Devuelve una fila por niño, ordenada por alias, con su avance.

    Si se recibe ``alias``, solo se incluyen los niños cuyo alias contiene ese
    texto, sin distinguir mayúsculas de minúsculas.
    """
    ninos = sesion.exec(select(Nino).order_by(Nino.alias)).all()
    if alias:
        texto = alias.strip().lower()
        ninos = [nino for nino in ninos if texto in nino.alias.lower()]

    filas = []
    for nino in ninos:
        intentos = sesion.exec(select(Intento).where(Intento.nino_id == nino.id)).all()
        filas.append(
            {
                "nino_id": nino.id,
                "alias": nino.alias,
                "avatar": nino.avatar,
                "intentos": len(intentos),
                "actividades_completadas": len(
                    {intento.actividad_id for intento in intentos}
                ),
                "tiempo_juego_segundos": sum(
                    intento.duracion_segundos for intento in intentos
                ),
            }
        )
    return filas
