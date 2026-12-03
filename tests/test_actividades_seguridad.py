from collections.abc import Iterator

import pytest
from fastapi.testclient import TestClient

from app.main import app

CLAVE_PRUEBA = "clave-segura-para-pruebas"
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


def test_escritura_falla_si_no_hay_clave_configurada(
    cliente: TestClient, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.delenv("ADMIN_API_KEY", raising=False)

    respuesta = cliente.post("/api/actividades", json=ACTIVIDAD)

    assert respuesta.status_code == 503


def test_escrituras_requieren_clave_y_no_devuelven_respuestas(
    cliente: TestClient, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setenv("ADMIN_API_KEY", CLAVE_PRUEBA)

    sin_clave = cliente.post("/api/actividades", json=ACTIVIDAD)
    assert sin_clave.status_code == 401

    headers = {"Authorization": f"Bearer {CLAVE_PRUEBA}"}
    creada = cliente.post("/api/actividades", json=ACTIVIDAD, headers=headers)
    assert creada.status_code == 201
    assert all(
        "respuesta_correcta" not in pregunta for pregunta in creada.json()["preguntas"]
    )

    actividad_id = creada.json()["id"]
    actualizada = cliente.put(
        f"/api/actividades/{actividad_id}",
        json=ACTIVIDAD,
        headers=headers,
    )
    assert actualizada.status_code == 200
    assert all(
        "respuesta_correcta" not in pregunta
        for pregunta in actualizada.json()["preguntas"]
    )

    sin_clave = cliente.put(f"/api/actividades/{actividad_id}", json=ACTIVIDAD)
    assert sin_clave.status_code == 401

    sin_clave = cliente.delete(f"/api/actividades/{actividad_id}")
    assert sin_clave.status_code == 401

    eliminada = cliente.delete(f"/api/actividades/{actividad_id}", headers=headers)
    assert eliminada.status_code == 204
