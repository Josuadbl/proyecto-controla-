from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session
from ..db import get_session
from ..models import Usuario
from ..crud import create_usuario, get_usuario_by_email

router = APIRouter(prefix="/users", tags=["Users"])


@router.post("/register")
def register(usuario: Usuario, session: Session = Depends(get_session)):
    existing = get_usuario_by_email(session, usuario.correo)
    if existing:
        raise HTTPException(status_code=400, detail="Correo ya registrado")

    created = create_usuario(session, usuario)
    return created


@router.get("/{user_id}")
def read_user(user_id: int, session: Session = Depends(get_session)):
    user = session.get(Usuario, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    return user
