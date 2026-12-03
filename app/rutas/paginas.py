"""Páginas HTML de la aplicación."""

from pathlib import Path
from typing import Annotated

from fastapi import APIRouter, Depends, Request
from fastapi.responses import FileResponse, HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from sqlmodel import Session

from app import proyecto
from app.db import obtener_sesion
from app.modelos import Nino
from app.servicios import actividades as servicio_actividades
from app.servicios.juego import obtener_actividad

CARPETA_APP = Path(__file__).resolve().parent.parent
plantillas = Jinja2Templates(directory=CARPETA_APP / "templates")

router = APIRouter(include_in_schema=False)
EMOJIS_AVATARES = {
    "colibri": "🐦",
    "tortuga": "🐢",
    "delfin": "🐬",
    "jaguar": "🐆",
    "buho": "🦉",
    "rana": "🐸",
}


@router.get("/", response_class=HTMLResponse)
def inicio(request: Request):
    return plantillas.TemplateResponse(
        request,
        "inicio.html",
        {
            "aprendiz": proyecto.APRENDIZ,
            "curso": proyecto.CURSO,
            "mecanica": proyecto.MECANICA,
            "version": proyecto.VERSION,
        },
    )


@router.get("/sw.js")
def service_worker():
    """El service worker se sirve desde la raíz para controlar todo el sitio."""
    return FileResponse(
        CARPETA_APP / "static" / "sw.js",
        media_type="application/javascript",
        headers={"Cache-Control": "no-cache"},
    )


@router.get("/entrar", response_class=HTMLResponse)
def pagina_entrada(request: Request):
    return plantillas.TemplateResponse(request, "entrar.html", {})


@router.get("/juego", response_class=HTMLResponse)
def pagina_juego(
    request: Request,
    sesion: Annotated[Session, Depends(obtener_sesion)],
):
    nino = _nino_de_sesion(request, sesion)
    if nino is None:
        return RedirectResponse("/entrar", status_code=303)

    avatar = request.session.get("avatar", nino.avatar)
    return plantillas.TemplateResponse(
        request,
        "juego.html",
        {
            "nino": nino,
            "avatar_emoji": EMOJIS_AVATARES.get(avatar, "🙂"),
            "actividades": servicio_actividades.listar_actividades(sesion),
        },
    )


@router.get("/juego/{actividad_id}", response_class=HTMLResponse)
def pagina_jugar(
    actividad_id: int,
    request: Request,
    sesion: Annotated[Session, Depends(obtener_sesion)],
):
    nino = _nino_de_sesion(request, sesion)
    if nino is None:
        return RedirectResponse("/entrar", status_code=303)
    if obtener_actividad(sesion, actividad_id) is None:
        return HTMLResponse("Actividad no encontrada.", status_code=404)

    return plantillas.TemplateResponse(
        request,
        "jugar.html",
        {"actividad_id": actividad_id, "alias": nino.alias},
    )


@router.post("/salir")
def salir(request: Request):
    request.session.clear()
    return RedirectResponse("/entrar", status_code=303)


def _nino_de_sesion(request: Request, sesion: Session) -> Nino | None:
    nino_id = request.session.get("nino_id")
    if type(nino_id) is not int:
        return None
    return sesion.get(Nino, nino_id)
