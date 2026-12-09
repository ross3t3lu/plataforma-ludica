"""Dependencias compartidas de las rutas."""

from typing import Annotated

from fastapi import Depends, HTTPException, Request
from sqlmodel import Session

from app.db import obtener_sesion
from app.modelos import Nino

SesionDep = Annotated[Session, Depends(obtener_sesion)]


def nino_actual(request: Request, sesion: SesionDep) -> Nino:
    """Obtiene el niño de la sesión o responde que no hay ingreso activo."""
    nino_id = request.session.get("nino_id")
    if type(nino_id) is not int:
        raise HTTPException(status_code=401, detail="No hay un niño en la sesión.")

    nino = sesion.get(Nino, nino_id)
    if nino is None:
        raise HTTPException(status_code=401, detail="No hay un niño en la sesión.")
    return nino
