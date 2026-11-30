"""Rutas de la API para gestionar actividades."""

from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Response
from sqlmodel import Session

from app.db import obtener_sesion
from app.esquemas.actividades import ActividadEntrada, ActividadRespuesta
from app.servicios import actividades as servicio_actividades

router = APIRouter(prefix="/api/actividades", tags=["Actividades"])


@router.get("", response_model=list[ActividadRespuesta])
def listar_actividades(
    sesion: Annotated[Session, Depends(obtener_sesion)],
) -> list[ActividadRespuesta]:
    return servicio_actividades.listar_actividades(sesion)


@router.post("", response_model=ActividadRespuesta, status_code=201)
def crear_actividad(
    datos: ActividadEntrada,
    sesion: Annotated[Session, Depends(obtener_sesion)],
) -> ActividadRespuesta:
    return servicio_actividades.crear_actividad(sesion, datos)


@router.get("/{actividad_id}", response_model=ActividadRespuesta)
def obtener_actividad(
    actividad_id: int,
    sesion: Annotated[Session, Depends(obtener_sesion)],
) -> ActividadRespuesta:
    actividad = servicio_actividades.obtener_actividad(sesion, actividad_id)
    if actividad is None:
        raise HTTPException(status_code=404, detail="Actividad no encontrada.")
    return actividad


@router.put("/{actividad_id}", response_model=ActividadRespuesta)
def actualizar_actividad(
    actividad_id: int,
    datos: ActividadEntrada,
    sesion: Annotated[Session, Depends(obtener_sesion)],
) -> ActividadRespuesta:
    actividad = servicio_actividades.actualizar_actividad(sesion, actividad_id, datos)
    if actividad is None:
        raise HTTPException(status_code=404, detail="Actividad no encontrada.")
    return actividad


@router.delete("/{actividad_id}", status_code=204, response_class=Response)
def eliminar_actividad(
    actividad_id: int,
    sesion: Annotated[Session, Depends(obtener_sesion)],
) -> Response:
    if not servicio_actividades.eliminar_actividad(sesion, actividad_id):
        raise HTTPException(status_code=404, detail="Actividad no encontrada.")
    return Response(status_code=204)
