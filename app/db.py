"""Configuración y dependencias de acceso a la base de datos."""

import os
from collections.abc import Iterator

from sqlalchemy import Engine, create_engine
from sqlmodel import Session, SQLModel

import app.modelos  # noqa: F401

DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./plataforma.db")

argumentos_motor = {"check_same_thread": False} if DATABASE_URL.startswith("sqlite") else {}
motor: Engine = create_engine(DATABASE_URL, connect_args=argumentos_motor, echo=True)


def crear_tablas() -> None:
    """Crea las tablas declaradas en los modelos."""
    SQLModel.metadata.create_all(motor)


def obtener_sesion() -> Iterator[Session]:
    """Entrega una sesión de base de datos y la cierra al terminar la petición."""
    with Session(motor) as sesion:
        yield sesion
