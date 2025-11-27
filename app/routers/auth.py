from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from sqlmodel import Session
from ..db import get_session
from ..models import Usuario
from ..auth import hash_password, verify_password, create_access_token
from ..deps import get_current_user
from ..schemas import RegisterUser


router = APIRouter(prefix="/auth", tags=["Auth"])


@router.post("/register")
def register(data: OAuth2PasswordRequestForm = Depends(),
             session: Session = Depends(get_session)):

    existing = session.query(Usuario).filter(Usuario.correo == data.username).first()
    if existing:
        raise HTTPException(400, "El correo ya está registrado")

    user = Usuario(
        nombre_completo=data.username,
        correo=data.username,
        contraseña=hash_password(data.password)
    )

    session.add(user)
    session.commit()
    session.refresh(user)

    return {"message": "Usuario creado", "user_id": user.id}


@router.post("/login")
def login(data: OAuth2PasswordRequestForm = Depends(),
          session: Session = Depends(get_session)):

    user = session.query(Usuario).filter(Usuario.correo == data.username).first()
    if not user or not verify_password(data.password, user.contraseña):
        raise HTTPException(401, "Credenciales incorrectas")

    token = create_access_token({"sub": str(user.id)})

    return {"access_token": token, "token_type": "bearer"}


@router.get("/me")
def me(user: Usuario = Depends(get_current_user)):
    return user


@router.post("/register")
def register(user_data: RegisterUser, session: Session = Depends(get_session)):
    existing = session.query(Usuario).filter(Usuario.correo == user_data.correo).first()
    if existing:
        raise HTTPException(400, "El correo ya está registrado")

    user = Usuario(
        nombre_completo=user_data.nombre_completo,
        correo=user_data.correo,
        contraseña=hash_password(user_data.password)
    )

    session.add(user)
    session.commit()
    session.refresh(user)

    return {"message": "Usuario creado", "user_id": user.id}
