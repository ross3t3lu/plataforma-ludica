"""Funciones para manejar fechas del dominio."""

from datetime import datetime, timedelta, timezone


def ahora_colombia() -> datetime:
    """Devuelve la hora de Colombia como fecha sin zona horaria."""
    return datetime.now(timezone(timedelta(hours=-5))).replace(tzinfo=None)
