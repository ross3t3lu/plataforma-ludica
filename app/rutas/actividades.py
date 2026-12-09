"""Rutas de la API para gestionar actividades."""

from fastapi import APIRouter, HTTPException, Response

from app.esquemas.actividades import (
    ActividadEntrada,
    ActividadRespuesta,
    ActividadRespuestaDocente,
)
from app.rutas.dependencias import DocenteDep, SesionDep
from app.servicios import actividades as servicio_actividades

router = APIRouter(prefix="/api/actividades", tags=["Actividades"])


@router.get("", response_model=list[ActividadRespuesta])
def listar_actividades(
    sesion: SesionDep,
) -> list[ActividadRespuesta]:
    return servicio_actividades.listar_actividades(sesion)


@router.post(
    "",
    response_model=ActividadRespuestaDocente,
    status_code=201,
)
def crear_actividad(
    datos: ActividadEntrada,
    sesion: SesionDep,
    docente: DocenteDep,
) -> ActividadRespuestaDocente:
    return servicio_actividades.crear_actividad(sesion, datos)


@router.get("/{actividad_id}", response_model=ActividadRespuesta)
def obtener_actividad(
    actividad_id: int,
    sesion: SesionDep,
) -> ActividadRespuesta:
    actividad = servicio_actividades.obtener_actividad(sesion, actividad_id)
    if actividad is None:
        raise HTTPException(status_code=404, detail="Actividad no encontrada.")
    return actividad


@router.put(
    "/{actividad_id}",
    response_model=ActividadRespuestaDocente,
)
def actualizar_actividad(
    actividad_id: int,
    datos: ActividadEntrada,
    sesion: SesionDep,
    docente: DocenteDep,
) -> ActividadRespuestaDocente:
    actividad = servicio_actividades.actualizar_actividad(sesion, actividad_id, datos)
    if actividad is None:
        raise HTTPException(status_code=404, detail="Actividad no encontrada.")
    return actividad


@router.delete(
    "/{actividad_id}",
    status_code=204,
    response_class=Response,
)
def eliminar_actividad(
    actividad_id: int,
    sesion: SesionDep,
    docente: DocenteDep,
) -> Response:
    if not servicio_actividades.eliminar_actividad(sesion, actividad_id):
        raise HTTPException(status_code=404, detail="Actividad no encontrada.")
    return Response(status_code=204)
