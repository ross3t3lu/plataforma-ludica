"""Fixtures compartidas para las pruebas de aceptación del juego."""

import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session, SQLModel, create_engine
from sqlmodel.pool import StaticPool

from app.db import obtener_sesion
from app.main import app


@pytest.fixture
def sesion():
    motor = create_engine(
        "sqlite://", connect_args={"check_same_thread": False}, poolclass=StaticPool
    )
    SQLModel.metadata.create_all(motor)
    with Session(motor) as sesion_prueba:
        yield sesion_prueba
    motor.dispose()


@pytest.fixture
def cliente(sesion):
    app.dependency_overrides[obtener_sesion] = lambda: sesion
    yield TestClient(app)
    app.dependency_overrides.clear()


@pytest.fixture
def clase(sesion):
    from app.modelos import Actividad, Clase, Nino, Pregunta

    clase_prueba = Clase(nombre="Clase de prueba", codigo="ABC123")
    sesion.add(clase_prueba)
    sesion.flush()
    sesion.add(Nino(alias="Colibrí", avatar="colibri", clase_id=clase_prueba.id))
    sesion.add(Nino(alias="Tortuga", avatar="tortuga", clase_id=clase_prueba.id))

    actividad = Actividad(titulo="Actividad de prueba", orden=1)
    sesion.add(actividad)
    sesion.flush()
    for numero in range(1, 6):
        sesion.add(
            Pregunta(
                enunciado=f"Pregunta {numero}",
                opciones=["A", "B", "C"],
                respuesta_correcta="B",
                actividad_id=actividad.id,
            )
        )
    sesion.commit()
    return clase_prueba


@pytest.fixture
def cliente_nino(cliente, sesion, clase):
    from sqlmodel import select

    from app.modelos import Nino

    nino = sesion.exec(select(Nino).where(Nino.alias == "Colibrí")).one()
    respuesta = cliente.post(
        "/api/ingreso",
        json={"codigo": "ABC123", "nino_id": nino.id, "avatar": "rana"},
    )
    assert respuesta.status_code == 200
    return cliente
