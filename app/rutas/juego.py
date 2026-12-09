"""Endpoints de juego y progreso del niño."""

from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status

from app.esquemas.juego import (
    ActividadJuego,
    IntentoEntrada,
    IntentoResultado,
    PreguntaJuego,
    RespuestaEntrada,
    RespuestaResultado,
)
from app.modelos import Nino
from app.rutas.dependencias import SesionDep, nino_actual
from app.servicios import juego as servicio_juego
from app.servicios import mecanica as servicio_mecanica

router = APIRouter(prefix="/api", tags=["Juego"])
NinoActual = Annotated[Nino, Depends(nino_actual)]


@router.get(
    "/actividades/{actividad_id}/jugar",
    response_model=ActividadJuego,
)
def cargar_actividad(
    actividad_id: int,
    sesion: SesionDep,
    nino: NinoActual,
) -> ActividadJuego:
    actividad = servicio_juego.obtener_actividad(sesion, actividad_id)
    if actividad is None:
        raise HTTPException(status_code=404, detail="Actividad no encontrada.")
    if actividad.id is None:
        raise RuntimeError("La actividad recuperada no tiene identificador.")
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
            if pregunta.id is not None
        ],
    )


@router.post(
    "/actividades/{actividad_id}/respuestas",
    response_model=RespuestaResultado,
)
def revisar_respuesta(
    actividad_id: int,
    datos: RespuestaEntrada,
    sesion: SesionDep,
    nino: NinoActual,
) -> RespuestaResultado:
    pregunta = servicio_juego.obtener_pregunta(
        sesion, actividad_id, datos.pregunta_id
    )
    if pregunta is None:
        raise HTTPException(status_code=404, detail="Pregunta no encontrada.")
    correcta = datos.respuesta == pregunta.respuesta_correcta
    return RespuestaResultado(
        correcta=correcta,
        respuesta_correcta=pregunta.respuesta_correcta,
    )


@router.post(
    "/intentos",
    response_model=IntentoResultado,
    status_code=status.HTTP_201_CREATED,
)
def guardar_intento(
    datos: IntentoEntrada,
    sesion: SesionDep,
    nino: NinoActual,
) -> IntentoResultado:
    actividad = servicio_juego.obtener_actividad(sesion, datos.actividad_id)
    if actividad is None:
        raise HTTPException(status_code=404, detail="Actividad no encontrada.")
    if nino.id is None:
        raise RuntimeError("El niño de la sesión no tiene identificador.")

    intento = servicio_juego.registrar_intento(sesion, nino, datos)
    servicio_mecanica.al_registrar_intento(sesion, nino.id)
    if intento.id is None:
        raise RuntimeError("El intento guardado no tiene identificador.")
    return IntentoResultado(
        id=intento.id,
        actividad_id=datos.actividad_id,
        aciertos=datos.aciertos,
        total=datos.total,
        porcentaje=servicio_juego.calcular_porcentaje(datos.aciertos, datos.total),
        fecha=intento.fecha,
    )


@router.get("/progreso")
def obtener_progreso(
    sesion: SesionDep,
    nino: NinoActual,
) -> dict[str, list[dict[str, int | str | bool]]]:
    if nino.id is None:
        raise RuntimeError("El niño de la sesión no tiene identificador.")
    return servicio_mecanica.progreso(sesion, nino.id)
