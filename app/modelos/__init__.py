"""Modelos de datos con SQLModel."""

from datetime import datetime, timezone

from sqlalchemy import JSON, Column
from sqlmodel import Field, Relationship, SQLModel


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


class Actividad(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    titulo: str
    descripcion: str = Field(default="")
    orden: int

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
    fecha: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

    nino: Nino = Relationship(back_populates="intentos")
    actividad: Actividad = Relationship(back_populates="intentos")
