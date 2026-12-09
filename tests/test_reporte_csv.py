"""Extra 2: el docente descarga el reporte de progreso en formato CSV."""

import csv
import io

import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session, SQLModel, create_engine
from sqlmodel.pool import StaticPool

from app.db import obtener_sesion
from app.main import app
from app.modelos import Actividad, Clase, Intento, Nino
from app.servicios.docentes import crear_docente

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
def cliente(sesion):
    app.dependency_overrides[obtener_sesion] = lambda: sesion
    yield TestClient(app)
    app.dependency_overrides.clear()


@pytest.fixture
def cliente_docente(cliente, sesion):
    crear_docente(sesion, "docente", CONTRASENA_PRUEBA)
    respuesta = cliente.post(
        "/api/docente/ingreso",
        json={"usuario": "docente", "contrasena": CONTRASENA_PRUEBA},
    )
    assert respuesta.status_code == 200
    return cliente


@pytest.fixture
def datos(sesion):
    clase = Clase(nombre="Clase de prueba", codigo="ABC123")
    sesion.add(clase)
    sesion.flush()
    colibri = Nino(alias="Colibrí", avatar="colibri", clase_id=clase.id)
    tortuga = Nino(alias="Tortuga", avatar="tortuga", clase_id=clase.id)
    actividad = Actividad(titulo="Actividad de prueba", orden=1)
    sesion.add(colibri)
    sesion.add(tortuga)
    sesion.add(actividad)
    sesion.flush()
    for segundos in (60, 90):
        sesion.add(
            Intento(
                nino_id=colibri.id,
                actividad_id=actividad.id,
                aciertos=3,
                total=5,
                duracion_segundos=segundos,
            )
        )
    sesion.commit()


def leer_csv(respuesta):
    return list(csv.DictReader(io.StringIO(respuesta.text)))


def test_csv_sin_ingreso_redirige(cliente):
    respuesta = cliente.get("/docente/reporte.csv", follow_redirects=False)
    assert respuesta.status_code == 303
    assert respuesta.headers["location"] == "/docente/ingreso"


def test_csv_con_una_fila_por_nino(cliente_docente, datos):
    respuesta = cliente_docente.get("/docente/reporte.csv")
    assert respuesta.status_code == 200
    assert respuesta.headers["content-type"].startswith("text/csv")
    assert "reporte.csv" in respuesta.headers["content-disposition"]
    filas = leer_csv(respuesta)
    assert list(filas[0]) == [
        "alias",
        "intentos",
        "actividades_completadas",
        "minutos_de_juego",
    ]
    assert filas == [
        {
            "alias": "Colibrí",
            "intentos": "2",
            "actividades_completadas": "1",
            "minutos_de_juego": "2.5",
        },
        {
            "alias": "Tortuga",
            "intentos": "0",
            "actividades_completadas": "0",
            "minutos_de_juego": "0.0",
        },
    ]


def test_csv_respeta_el_filtro_por_alias(cliente_docente, datos):
    filas = leer_csv(cliente_docente.get("/docente/reporte.csv", params={"alias": "TORT"}))
    assert [fila["alias"] for fila in filas] == ["Tortuga"]


def test_pagina_tiene_enlace_para_descargar(cliente_docente, datos):
    texto = cliente_docente.get("/docente/reporte").text
    assert "Descargar CSV" in texto
    assert "/docente/reporte.csv" in texto
