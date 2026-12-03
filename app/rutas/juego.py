"""Rutas de la API para jugar y registrar intentos."""

from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session

from app.db import obtener_sesion
from app.esquemas.juego import (
    ActividadJuego,
    IntentoEntrada,
    IntentoResultado,
    PreguntaJuego,
    RespuestaEntrada,
    RespuestaResultado,
)
from app.modelos import Nino
from app.rutas.dependencias import nino_actual
from app.servicios import juego as servicio_juego

router = APIRouter(tags=["Juego"])


@router.get(
    "/api/actividades/{actividad_id}/jugar",
    response_model=ActividadJuego,
)
def jugar_actividad(
    actividad_id: int,
    sesion: Annotated[Session, Depends(obtener_sesion)],
    _: Annotated[Nino, Depends(nino_actual)],
) -> ActividadJuego:
    actividad = servicio_juego.obtener_actividad(sesion, actividad_id)
    if actividad is None:
        raise HTTPException(status_code=404, detail="Actividad no encontrada.")
    return ActividadJuego(
        id=actividad.id,
        titulo=actividad.titulo,
        descripcion=actividad.descripcion,
        preguntas=[
            PreguntaJuego(
                id=pregunta.id,
                enunciado=pregunta.enunciado,
                opciones=pregunta.opciones,
            )
            for pregunta in actividad.preguntas
        ],
    )


@router.post(
    "/api/actividades/{actividad_id}/respuestas",
    response_model=RespuestaResultado,
)
def responder_pregunta(
    actividad_id: int,
    datos: RespuestaEntrada,
    sesion: Annotated[Session, Depends(obtener_sesion)],
    _: Annotated[Nino, Depends(nino_actual)],
) -> RespuestaResultado:
    pregunta = servicio_juego.obtener_pregunta(
        sesion, actividad_id, datos.pregunta_id
    )
    if pregunta is None:
        raise HTTPException(status_code=404, detail="Pregunta no encontrada.")
    return RespuestaResultado(
        correcta=datos.respuesta == pregunta.respuesta_correcta,
        respuesta_correcta=pregunta.respuesta_correcta,
    )


@router.post(
    "/api/intentos",
    response_model=IntentoResultado,
    status_code=201,
)
def crear_intento(
    datos: IntentoEntrada,
    sesion: Annotated[Session, Depends(obtener_sesion)],
    nino: Annotated[Nino, Depends(nino_actual)],
) -> IntentoResultado:
    if servicio_juego.obtener_actividad(sesion, datos.actividad_id) is None:
        raise HTTPException(status_code=404, detail="Actividad no encontrada.")
    intento = servicio_juego.registrar_intento(sesion, nino, datos)
    return IntentoResultado(
        id=intento.id,
        actividad_id=intento.actividad_id,
        aciertos=intento.aciertos,
        total=intento.total,
        porcentaje=servicio_juego.calcular_porcentaje(
            intento.aciertos, intento.total
        ),
        fecha=intento.fecha,
    )
