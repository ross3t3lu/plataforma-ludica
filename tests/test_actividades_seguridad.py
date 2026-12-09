from collections.abc import Iterator
from uuid import uuid4

import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session

from app.db import motor
from app.main import app
from app.servicios.docentes import crear_docente

ACTIVIDAD = {
    "titulo": "Actividad de prueba",
    "descripcion": "Contenido ficticio",
    "orden": 99,
    "preguntas": [
        {
            "enunciado": f"Pregunta {numero}",
            "opciones": ["uno", "dos", "tres"],
            "respuesta_correcta": "uno",
        }
        for numero in range(1, 6)
    ],
}


@pytest.fixture
def cliente() -> Iterator[TestClient]:
    with TestClient(app) as cliente_prueba:
        yield cliente_prueba


def test_lectura_publica_no_expone_respuestas_correctas(cliente: TestClient) -> None:
    respuesta = cliente.get("/api/actividades")

    assert respuesta.status_code == 200
    assert respuesta.json()
    assert all(
        "respuesta_correcta" not in pregunta
        for actividad in respuesta.json()
        for pregunta in actividad["preguntas"]
    )


def test_escritura_sin_ingreso_docente_responde_401(cliente: TestClient) -> None:
    respuesta = cliente.post("/api/actividades", json=ACTIVIDAD)

    assert respuesta.status_code == 401


def test_docente_autenticado_ve_respuestas_y_el_publico_no(
    cliente: TestClient,
) -> None:
    usuario = f"docente-{uuid4().hex}"
    contrasena = "clave-de-prueba"
    with Session(motor) as sesion:
        crear_docente(sesion, usuario, contrasena)

    ingreso = cliente.post(
        "/api/docente/ingreso",
        json={"usuario": usuario, "contrasena": contrasena},
    )
    assert ingreso.status_code == 200

    creada = cliente.post("/api/actividades", json=ACTIVIDAD)
    assert creada.status_code == 201
    assert all(pregunta["respuesta_correcta"] == "uno" for pregunta in creada.json()["preguntas"])

    actividad_id = creada.json()["id"]
    actualizada = cliente.put(
        f"/api/actividades/{actividad_id}",
        json=ACTIVIDAD,
    )
    assert actualizada.status_code == 200
    assert all(
        pregunta["respuesta_correcta"] == "uno"
        for pregunta in actualizada.json()["preguntas"]
    )

    lectura_publica = cliente.get(f"/api/actividades/{actividad_id}")
    assert lectura_publica.status_code == 200
    assert all(
        "respuesta_correcta" not in pregunta
        for pregunta in lectura_publica.json()["preguntas"]
    )

    eliminada = cliente.delete(f"/api/actividades/{actividad_id}")
    assert eliminada.status_code == 204
