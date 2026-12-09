"""Configuración y dependencias de acceso a la base de datos."""

import os
from collections.abc import Iterator

from sqlalchemy import Engine, create_engine, inspect, text
from sqlmodel import Session, SQLModel

import app.modelos  # noqa: F401


def normalizar_url_database(url: str) -> str:
    """Usa el controlador psycopg 3 para URLs de PostgreSQL."""
    if url.startswith("postgres://"):
        return url.replace("postgres://", "postgresql+psycopg://", 1)
    if url.startswith("postgresql://"):
        return url.replace("postgresql://", "postgresql+psycopg://", 1)
    return url


DATABASE_URL = normalizar_url_database(
    os.getenv("DATABASE_URL", "sqlite:///./plataforma.db")
)

argumentos_motor = {"check_same_thread": False} if DATABASE_URL.startswith("sqlite") else {}
motor: Engine = create_engine(DATABASE_URL, connect_args=argumentos_motor)


def crear_tablas() -> None:
    """Crea tablas declaradas y añade la columna de misión a bases existentes."""
    SQLModel.metadata.create_all(motor)
    inspector = inspect(motor)
    columnas_actividad = {
        columna["name"] for columna in inspector.get_columns("actividad")
    }
    if "mision_id" not in columnas_actividad:
        with motor.begin() as conexion:
            conexion.execute(
                text(
                    "ALTER TABLE actividad "
                    "ADD COLUMN mision_id INTEGER REFERENCES mision(id)"
                )
            )


def obtener_sesion() -> Iterator[Session]:
    """Entrega una sesión de base de datos y la cierra al terminar la petición."""
    with Session(motor) as sesion:
        yield sesion
