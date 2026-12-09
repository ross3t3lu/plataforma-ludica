"""Operaciones de negocio para crear y autenticar docentes."""

from sqlmodel import Session, select

from app.modelos import Docente
from app.servicios.seguridad import generar_hash, verificar_contrasena


def crear_docente(sesion: Session, usuario: str, contrasena: str) -> Docente:
    usuario_normalizado = usuario.strip()
    if not usuario_normalizado:
        raise ValueError("El usuario no puede estar vacío.")

    existente = sesion.exec(
        select(Docente).where(Docente.usuario == usuario_normalizado)
    ).first()
    if existente is not None:
        raise ValueError("Ya existe un docente con ese usuario.")

    docente = Docente(
        usuario=usuario_normalizado,
        hash_contrasena=generar_hash(contrasena),
    )
    sesion.add(docente)
    sesion.commit()
    sesion.refresh(docente)
    if docente.id is None:
        raise RuntimeError("El docente creado no recibió un identificador.")
    return docente


def autenticar(sesion: Session, usuario: str, contrasena: str) -> Docente | None:
    usuario_normalizado = usuario.strip()
    docente = sesion.exec(
        select(Docente).where(Docente.usuario == usuario_normalizado)
    ).first()
    if docente is None or not verificar_contrasena(
        contrasena, docente.hash_contrasena
    ):
        return None
    return docente
