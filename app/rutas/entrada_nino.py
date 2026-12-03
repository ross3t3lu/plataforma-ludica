"""Rutas mínimas de sesión para el ingreso del niño."""

from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Request
from pydantic import BaseModel, ConfigDict, Field
from sqlmodel import Session, select

from app.db import obtener_sesion
from app.modelos import Clase, Nino
from app.rutas.dependencias import nino_actual

router = APIRouter(tags=["Niños"])


class IngresoNino(BaseModel):
    codigo: str = Field(min_length=6, max_length=6)
    nino_id: int = Field(gt=0)
    avatar: str = Field(
        pattern=r"^(colibri|tortuga|delfin|jaguar|buho|rana)$"
    )


class NinoActual(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    alias: str
    avatar: str


class NinoSeleccionable(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    alias: str


@router.get(
    "/api/clases/{codigo}/ninos",
    response_model=list[NinoSeleccionable],
)
def listar_ninos_de_clase(
    codigo: str,
    sesion: Annotated[Session, Depends(obtener_sesion)],
) -> list[NinoSeleccionable]:
    clase = sesion.exec(select(Clase).where(Clase.codigo == codigo.upper())).first()
    if clase is None:
        raise HTTPException(status_code=404, detail="Clase no encontrada.")

    ninos = sesion.exec(
        select(Nino).where(Nino.clase_id == clase.id).order_by(Nino.id)
    ).all()
    return [NinoSeleccionable.model_validate(nino) for nino in ninos]


@router.post("/api/ingreso", response_model=NinoActual)
def ingresar_nino(
    datos: IngresoNino,
    request: Request,
    sesion: Annotated[Session, Depends(obtener_sesion)],
) -> NinoActual:
    clase = sesion.exec(select(Clase).where(Clase.codigo == datos.codigo)).first()
    if clase is None:
        raise HTTPException(status_code=404, detail="Clase no encontrada.")

    nino = sesion.get(Nino, datos.nino_id)
    if nino is None or nino.clase_id != clase.id:
        raise HTTPException(status_code=404, detail="Niño no encontrado en esa clase.")

    request.session.clear()
    request.session["nino_id"] = nino.id
    request.session["avatar"] = datos.avatar
    return NinoActual(id=nino.id, alias=nino.alias, avatar=datos.avatar)


@router.get("/api/yo", response_model=NinoActual)
def obtener_nino_actual(
    request: Request,
    nino: Annotated[Nino, Depends(nino_actual)],
) -> NinoActual:
    return NinoActual(
        id=nino.id,
        alias=nino.alias,
        avatar=request.session.get("avatar", nino.avatar),
    )
