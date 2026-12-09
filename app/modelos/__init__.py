"""Modelos de datos con SQLModel."""

from datetime import datetime

from sqlalchemy import JSON, Column, DateTime, UniqueConstraint
from sqlmodel import Field, Relationship, SQLModel

from app.servicios.fechas import ahora_colombia


class Clase(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    nombre: str
    codigo: str = Field(min_length=6, max_length=6, unique=True)

    ninos: list["Nino"] = Relationship(back_populates="clase")


class Nino(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    alias: str
    avatar: str
    clase_id: int = Field(foreign_key="clase.id")

    clase: Clase = Relationship(back_populates="ninos")
    intentos: list["Intento"] = Relationship(back_populates="nino")


class Docente(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    usuario: str = Field(unique=True, index=True)
    hash_contrasena: str


class Mision(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    nombre: str
    historia: str = Field(default="")


class InsigniaGanada(SQLModel, table=True):
    __table_args__ = (
        UniqueConstraint("nino_id", "mision_id", name="uq_insignia_nino_mision"),
    )

    id: int | None = Field(default=None, primary_key=True)
    nino_id: int = Field(foreign_key="nino.id")
    mision_id: int = Field(foreign_key="mision.id")


class Actividad(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    titulo: str
    descripcion: str = Field(default="")
    orden: int
    mision_id: int | None = Field(default=None, foreign_key="mision.id")

    preguntas: list["Pregunta"] = Relationship(back_populates="actividad")
    intentos: list["Intento"] = Relationship(back_populates="actividad")


class Pregunta(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    enunciado: str
    opciones: list[str] = Field(sa_column=Column(JSON, nullable=False))
    respuesta_correcta: str
    actividad_id: int = Field(foreign_key="actividad.id")

    actividad: Actividad = Relationship(back_populates="preguntas")


class Intento(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    nino_id: int = Field(foreign_key="nino.id")
    actividad_id: int = Field(foreign_key="actividad.id")
    aciertos: int
    total: int
    duracion_segundos: int
    fecha: datetime = Field(
        default_factory=ahora_colombia,
        sa_column=Column(DateTime, nullable=False),
    )

    nino: Nino = Relationship(back_populates="intentos")
    actividad: Actividad = Relationship(back_populates="intentos")
