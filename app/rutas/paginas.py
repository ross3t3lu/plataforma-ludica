"""Páginas HTML de la aplicación."""

from pathlib import Path
from typing import Annotated, Literal
from urllib.parse import quote

from fastapi import APIRouter, Form, HTTPException, Request
from fastapi.responses import FileResponse, HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates

from app import proyecto
from app.rutas.dependencias import SesionDep
from app.servicios import ninos as servicio_ninos

CARPETA_APP = Path(__file__).resolve().parent.parent
plantillas = Jinja2Templates(directory=CARPETA_APP / "templates")

router = APIRouter(include_in_schema=False)
AVATARES = ("colibri", "tortuga", "delfin", "jaguar", "buho", "rana")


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


@router.get("/entrar", response_class=HTMLResponse)
def formulario_codigo(request: Request):
    return plantillas.TemplateResponse(
        request, "entrar.html", {"aviso": None}
    )


@router.post("/entrar")
def enviar_codigo(
    codigo: Annotated[str, Form()],
) -> RedirectResponse:
    codigo_normalizado = codigo.strip().upper()
    return RedirectResponse(
        url=f"/entrar/{quote(codigo_normalizado, safe='')}", status_code=303
    )


@router.get("/entrar/{codigo}", response_class=HTMLResponse)
def elegir_nino(
    codigo: str, request: Request, sesion: SesionDep
):
    ninos = servicio_ninos.listar_ninos_de_clase(sesion, codigo)
    if ninos is None:
        return plantillas.TemplateResponse(
            request,
            "entrar.html",
            {"aviso": "No encontramos esa clase. Revisa el código e inténtalo otra vez."},
        )
    return plantillas.TemplateResponse(
        request,
        "elegir_nino.html",
        {"codigo": codigo, "ninos": ninos, "avatares": AVATARES},
    )


@router.post("/entrar/{codigo}")
def confirmar_ingreso(
    codigo: str,
    request: Request,
    sesion: SesionDep,
    nino_id: Annotated[int, Form()],
    avatar: Annotated[
        Literal["colibri", "tortuga", "delfin", "jaguar", "buho", "rana"],
        Form(),
    ],
) -> RedirectResponse:
    nino = servicio_ninos.ingresar_nino(sesion, codigo, nino_id, avatar)
    if nino is None:
        raise HTTPException(status_code=404, detail="Niño o clase no encontrados.")
    request.session["nino_id"] = nino.id
    return RedirectResponse(url="/juego", status_code=303)


@router.get("/sw.js")
def service_worker():
    """El service worker se sirve desde la raíz para controlar todo el sitio."""
    return FileResponse(
        CARPETA_APP / "static" / "sw.js",
        media_type="application/javascript",
        headers={"Cache-Control": "no-cache"},
    )
