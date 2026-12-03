"""Esquemas de entrada y salida para el juego."""

from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field, model_validator


class RespuestaEntrada(BaseModel):
    pregunta_id: int = Field(gt=0)
    respuesta: str


class IntentoEntrada(BaseModel):
    actividad_id: int = Field(gt=0)
    aciertos: int = Field(ge=0)
    total: int = Field(ge=1)
    duracion_segundos: int = Field(ge=0)

    @model_validator(mode="after")
    def validar_aciertos_no_superen_total(self):
        if self.aciertos > self.total:
            raise ValueError("Los aciertos no pueden superar el total de preguntas.")
        return self


class PreguntaJuego(BaseModel):
    id: int
    enunciado: str
    opciones: list[str]


class ActividadJuego(BaseModel):
    id: int
    titulo: str
    descripcion: str
    preguntas: list[PreguntaJuego]


class RespuestaResultado(BaseModel):
    correcta: bool
    respuesta_correcta: str


class IntentoResultado(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    actividad_id: int
    aciertos: int
    total: int
    porcentaje: float
    fecha: datetime
