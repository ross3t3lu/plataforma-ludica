"""Esquemas de entrada y salida para docentes."""

from pydantic import BaseModel, Field, field_validator


class IngresoDocente(BaseModel):
    usuario: str = Field(min_length=1, max_length=100)
    contrasena: str = Field(min_length=1)

    @field_validator("usuario")
    @classmethod
    def normalizar_usuario(cls, usuario: str) -> str:
        usuario = usuario.strip()
        if not usuario:
            raise ValueError("El usuario no puede estar vacío.")
        return usuario


class DocenteRespuesta(BaseModel):
    usuario: str


class FilaReporte(BaseModel):
    nino_id: int
    alias: str
    avatar: str
    intentos: int
    actividades_completadas: int
    tiempo_juego_segundos: int
