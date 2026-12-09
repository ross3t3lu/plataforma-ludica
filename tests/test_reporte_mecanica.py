"""Extra 1: el reporte del docente muestra el estado de la mecánica de cada niño."""

import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session, SQLModel, create_engine
from sqlmodel.pool import StaticPool

from app.db import obtener_sesion
from app.main import app
from app.modelos import Actividad, Clase, Intento, Mision, Nino
from app.servicios.docentes import crear_docente
from app.servicios.mecanica import al_registrar_intento

CONTRASENA_PRUEBA = "clave-de-prueba-123"


@pytest.fixture
def sesion():
    motor = create_engine(
        "sqlite://", connect_args={"check_same_thread": False}, poolclass=StaticPool
    )
    SQLModel.metadata.create_all(motor)
    with Session(motor) as sesion:
        yield sesion


@pytest.fixture
def cliente_docente(sesion):
    app.dependency_overrides[obtener_sesion] = lambda: sesion
    cliente = TestClient(app)
    crear_docente(sesion, "docente", CONTRASENA_PRUEBA)
    respuesta = cliente.post(
        "/api/docente/ingreso",
        json={"usuario": "docente", "contrasena": CONTRASENA_PRUEBA},
    )
    assert respuesta.status_code == 200
    yield cliente
    app.dependency_overrides.clear()


def preparar_nino_con_insignia(sesion):
    clase = Clase(nombre="Clase de prueba", codigo="ABC123")
    mision = Mision(nombre="Misión de prueba", historia="Historia corta.")
    sesion.add(clase)
    sesion.add(mision)
    sesion.flush()
    colibri = Nino(alias="Colibrí", avatar="colibri", clase_id=clase.id)
    tortuga = Nino(alias="Tortuga", avatar="tortuga", clase_id=clase.id)
    actividad = Actividad(titulo="Actividad de prueba", orden=1, mision_id=mision.id)
    sesion.add(colibri)
    sesion.add(tortuga)
    sesion.add(actividad)
    sesion.flush()
    sesion.add(
        Intento(
            nino_id=colibri.id,
            actividad_id=actividad.id,
            aciertos=4,
            total=5,
            duracion_segundos=30,
        )
    )
    sesion.commit()
    al_registrar_intento(sesion, colibri.id)


def test_reporte_muestra_la_mecanica_de_cada_nino(cliente_docente, sesion):
    preparar_nino_con_insignia(sesion)
    texto = cliente_docente.get("/docente/reporte").text
    assert "Misiones e insignias" in texto
    assert "Misión de prueba: 1 de 1 actividades ★ insignia" in texto
    assert "Misión de prueba: 0 de 1 actividades" in texto


def test_api_del_reporte_no_cambia(cliente_docente, sesion):
    preparar_nino_con_insignia(sesion)
    fila = cliente_docente.get("/api/reporte").json()[0]
    assert set(fila) == {
        "nino_id",
        "alias",
        "avatar",
        "intentos",
        "actividades_completadas",
        "tiempo_juego_segundos",
    }
