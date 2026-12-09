"""Rutas de la API para el ingreso y la sesión de los niños."""

from typing import Annotated, Literal

from fastapi import APIRouter, Depends, HTTPException, Request, Response
from pydantic import BaseModel, ConfigDict

from app.modelos import Nino
from app.rutas.dependencias import SesionDep, nino_actual
from app.servicios import ninos as servicio_ninos

AVATARES = Literal["colibri", "tortuga", "delfin", "jaguar", "buho", "rana"]

router = APIRouter(tags=["Niños"])


class NinoRespuesta(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    alias: str
    avatar: str


class IngresoNino(BaseModel):
    codigo: str
    nino_id: int
    avatar: AVATARES


@router.get("/api/clases/{codigo}/ninos", response_model=list[NinoRespuesta])
def listar_ninos(codigo: str, sesion: SesionDep) -> list[Nino]:
    ninos = servicio_ninos.listar_ninos_de_clase(sesion, codigo)
    if ninos is None:
        raise HTTPException(status_code=404, detail="Clase no encontrada.")
    return ninos


@router.post("/api/ingreso", response_model=NinoRespuesta)
def ingresar(
    datos: IngresoNino, request: Request, sesion: SesionDep
) -> Nino:
    nino = servicio_ninos.ingresar_nino(
        sesion, datos.codigo, datos.nino_id, datos.avatar
    )
    if nino is None:
        raise HTTPException(
            status_code=404,
            detail="La clase no existe o el niño no pertenece a ella.",
        )
    request.session["nino_id"] = nino.id
    return nino


@router.get("/api/yo", response_model=NinoRespuesta)
def obtener_nino_actual(
    nino: Annotated[Nino, Depends(nino_actual)],
) -> Nino:
    return nino


@router.post("/api/salida", status_code=204, response_class=Response)
def salir(request: Request) -> Response:
    request.session.pop("nino_id", None)
    return Response(status_code=204)
