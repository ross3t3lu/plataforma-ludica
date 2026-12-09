"""Endpoints de ingreso y salida del docente."""

from fastapi import APIRouter, HTTPException, Request, Response

from app.esquemas.docentes import DocenteRespuesta, IngresoDocente
from app.rutas.dependencias import SesionDep
from app.servicios import docentes as servicio_docentes

router = APIRouter(tags=["Docente"])


@router.post("/api/docente/ingreso", response_model=DocenteRespuesta)
def ingresar_docente(
    datos: IngresoDocente,
    request: Request,
    sesion: SesionDep,
) -> DocenteRespuesta:
    docente = servicio_docentes.autenticar(sesion, datos.usuario, datos.contrasena)
    if docente is None:
        raise HTTPException(status_code=401, detail="Usuario o contraseña incorrectos.")
    if docente.id is None:
        raise RuntimeError("El docente autenticado no tiene identificador.")

    request.session.clear()
    request.session["docente_id"] = docente.id
    return DocenteRespuesta(usuario=docente.usuario)


@router.post("/api/docente/salida", status_code=204, response_class=Response)
def salir_docente(request: Request) -> Response:
    request.session.pop("docente_id", None)
    return Response(status_code=204)

