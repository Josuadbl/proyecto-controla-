from sqlmodel import Session, select
from . import models


# -------------------------------
# USUARIOS
# -------------------------------
def create_usuario(session: Session, usuario: models.Usuario):
    session.add(usuario)
    session.commit()
    session.refresh(usuario)
    return usuario


def get_usuario_by_email(session: Session, correo: str):
    return session.exec(
        select(models.Usuario).where(models.Usuario.correo == correo)
    ).first()


def get_usuario(session: Session, usuario_id: int):
    return session.get(models.Usuario, usuario_id)


# -------------------------------
# INGRESOS
# -------------------------------
def create_ingreso(session: Session, ingreso: models.Ingreso):
    session.add(ingreso)
    session.commit()
    session.refresh(ingreso)
    return ingreso


def list_ingresos_by_usuario(session: Session, usuario_id: int):
    return session.exec(
        select(models.Ingreso).where(models.Ingreso.usuario_id == usuario_id)
    ).all()
