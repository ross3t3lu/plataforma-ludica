"""Esquemas de entrada y salida para las actividades."""

from pydantic import BaseModel, ConfigDict, Field, field_validator


class PreguntaEntrada(BaseModel):
    enunciado: str
    opciones: list[str] = Field(min_length=3, max_length=4)
    respuesta_correcta: str

    @field_validator("respuesta_correcta")
    @classmethod
    def validar_respuesta_correcta(cls, respuesta: str, info):
        if respuesta not in info.data.get("opciones", []):
            raise ValueError("La respuesta correcta debe estar entre las opciones.")
        return respuesta


class ActividadEntrada(BaseModel):
    titulo: str = Field(min_length=1)
    descripcion: str = ""
    orden: int
    preguntas: list[PreguntaEntrada] = Field(min_length=5)

    @field_validator("titulo")
    @classmethod
    def validar_titulo(cls, titulo: str) -> str:
        titulo = titulo.strip()
        if not titulo:
            raise ValueError("El título no puede estar vacío.")
        return titulo


class PreguntaRespuesta(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    enunciado: str
    opciones: list[str]


class ActividadRespuesta(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    titulo: str
    descripcion: str
    orden: int
    preguntas: list[PreguntaRespuesta]


class PreguntaRespuestaDocente(PreguntaRespuesta):
    respuesta_correcta: str


class ActividadRespuestaDocente(ActividadRespuesta):
    preguntas: list[PreguntaRespuestaDocente]
