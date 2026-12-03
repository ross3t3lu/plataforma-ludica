"""Dependencias de autenticación para las rutas."""

from typing import Annotated

from fastapi import Depends, HTTPException, Request
from sqlmodel import Session

from app.db import obtener_sesion
from app.modelos import Nino


def nino_actual(
    request: Request,
    sesion: Annotated[Session, Depends(obtener_sesion)],
) -> Nino:
    nino_id = request.session.get("nino_id")
    if type(nino_id) is not int:
        raise HTTPException(status_code=401, detail="Se requiere el ingreso de un niño.")

    nino = sesion.get(Nino, nino_id)
    if nino is None:
        request.session.clear()
        raise HTTPException(status_code=401, detail="La sesión del niño no es válida.")
    return nino
