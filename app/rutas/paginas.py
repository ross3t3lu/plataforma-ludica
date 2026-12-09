"""Páginas HTML de la aplicación."""

import csv
import io
from pathlib import Path
from typing import Annotated, Literal
from urllib.parse import quote

from fastapi import APIRouter, Form, HTTPException, Request
from fastapi.responses import FileResponse, HTMLResponse, RedirectResponse, Response
from fastapi.templating import Jinja2Templates
from sqlmodel import Session, select

from app import proyecto
from app.modelos import Docente, Mision, Nino
from app.rutas.dependencias import SesionDep
from app.servicios import actividades as servicio_actividades
from app.servicios import docentes as servicio_docentes
from app.servicios import mecanica as servicio_mecanica
from app.servicios import ninos as servicio_ninos
from app.servicios import reporte as servicio_reporte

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


@router.get("/docente/ingreso", response_class=HTMLResponse)
def formulario_ingreso_docente(request: Request):
    return plantillas.TemplateResponse(
        request,
        "docente_ingreso.html",
        {"aviso": None},
    )


@router.post("/docente/ingreso")
def confirmar_ingreso_docente(
    request: Request,
    sesion: SesionDep,
    usuario: Annotated[str, Form()],
    contrasena: Annotated[str, Form()],
):
    docente = servicio_docentes.autenticar(sesion, usuario, contrasena)
    if docente is None:
        return plantillas.TemplateResponse(
            request,
            "docente_ingreso.html",
            {"aviso": "Usuario o contraseña incorrectos."},
        )
    if docente.id is None:
        raise RuntimeError("El docente autenticado no tiene identificador.")
    request.session.clear()
    request.session["docente_id"] = docente.id
    return RedirectResponse(url="/docente/reporte", status_code=303)


def _docente_de_pagina(request: Request, sesion: Session) -> Docente | None:
    docente_id = request.session.get("docente_id")
    if type(docente_id) is not int:
        return None
    return sesion.get(Docente, docente_id)


def _resumen_mecanica(sesion: Session, nino_id: int) -> list[str]:
    """Convierte el progreso de Misiones e insignias en texto legible para el docente."""
    resumen = []
    for mision in servicio_mecanica.progreso(sesion, nino_id)["misiones"]:
        texto = f"{mision['nombre']}: {mision['completadas']} de {mision['total']} actividades"
        if mision["insignia"]:
            texto += " ★ insignia"
        resumen.append(texto)
    return resumen


def _filas_con_mecanica(sesion: Session, filas: list[dict]) -> list[dict]:
    return [{**fila, "mecanica": _resumen_mecanica(sesion, fila["nino_id"])} for fila in filas]


@router.get("/docente/reporte", response_class=HTMLResponse)
def reporte_docente(
    request: Request,
    sesion: SesionDep,
    alias: str | None = None,
):
    docente = _docente_de_pagina(request, sesion)
    if docente is None:
        return RedirectResponse(url="/docente/ingreso", status_code=303)
    return plantillas.TemplateResponse(
        request,
        "reporte.html",
        {
            "docente": docente,
            "filas": _filas_con_mecanica(
                sesion, servicio_reporte.reporte_progreso(sesion, alias)
            ),
            "mecanica": proyecto.MECANICA,
            "alias": alias or "",
        },
    )


@router.get("/docente/reporte.csv")
def reporte_docente_csv(
    request: Request,
    sesion: SesionDep,
    alias: str | None = None,
):
    """Descarga el reporte de progreso en CSV, con el tiempo de juego en minutos."""
    if _docente_de_pagina(request, sesion) is None:
        return RedirectResponse(url="/docente/ingreso", status_code=303)
    salida = io.StringIO()
    escritor = csv.writer(salida, lineterminator="\n")
    escritor.writerow(["alias", "intentos", "actividades_completadas", "minutos_de_juego"])
    for fila in servicio_reporte.reporte_progreso(sesion, alias):
        escritor.writerow(
            [
                fila["alias"],
                fila["intentos"],
                fila["actividades_completadas"],
                f"{fila['tiempo_juego_segundos'] / 60:.1f}",
            ]
        )
    return Response(
        content=salida.getvalue(),
        media_type="text/csv",
        headers={"Content-Disposition": 'attachment; filename="reporte.csv"'},
    )


@router.post("/docente/salir")
def salir_docente(request: Request) -> RedirectResponse:
    request.session.pop("docente_id", None)
    return RedirectResponse(url="/docente/ingreso", status_code=303)


def _nino_de_pagina(request: Request, sesion: Session) -> Nino | None:
    nino_id = request.session.get("nino_id")
    if type(nino_id) is not int:
        return None
    return sesion.get(Nino, nino_id)


@router.get("/juego", response_class=HTMLResponse)
def pagina_juego(request: Request, sesion: SesionDep):
    nino = _nino_de_pagina(request, sesion)
    if nino is None:
        return RedirectResponse(url="/entrar", status_code=303)
    if nino.id is None:
        raise RuntimeError("El niño de la sesión no tiene identificador.")

    actividades = servicio_actividades.listar_actividades(sesion)
    estado = servicio_mecanica.progreso(sesion, nino.id)
    misiones_modelo = {
        mision.id: mision
        for mision in sesion.exec(select(Mision).order_by(Mision.id)).all()
    }
    misiones = []
    for datos in estado["misiones"]:
        mision = misiones_modelo[datos["id"]]
        misiones.append(
            {
                **datos,
                "historia": mision.historia,
                "actividades": [
                    actividad
                    for actividad in actividades
                    if actividad.mision_id == mision.id
                ],
            }
        )
    otras_actividades = [
        actividad for actividad in actividades if actividad.mision_id is None
    ]

    return plantillas.TemplateResponse(
        request,
        "juego.html",
        {
            "nino": nino,
            "misiones": misiones,
            "otras_actividades": otras_actividades,
        },
    )


@router.get("/juego/{actividad_id}", response_class=HTMLResponse)
def pagina_jugar(
    actividad_id: int,
    request: Request,
    sesion: SesionDep,
):
    nino = _nino_de_pagina(request, sesion)
    if nino is None:
        return RedirectResponse(url="/entrar", status_code=303)
    actividad = servicio_actividades.obtener_actividad(sesion, actividad_id)
    if actividad is None:
        raise HTTPException(status_code=404, detail="Actividad no encontrada.")
    return plantillas.TemplateResponse(
        request,
        "jugar.html",
        {"actividad": actividad, "nino": nino},
    )


@router.post("/salir")
def salir(request: Request) -> RedirectResponse:
    request.session.clear()
    return RedirectResponse(url="/entrar", status_code=303)


@router.get("/sw.js")
def service_worker():
    """El service worker se sirve desde la raíz para controlar todo el sitio."""
    return FileResponse(
        CARPETA_APP / "static" / "sw.js",
        media_type="application/javascript",
        headers={"Cache-Control": "no-cache"},
    )
