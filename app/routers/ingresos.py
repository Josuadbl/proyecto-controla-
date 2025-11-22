from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session
from ..db import get_session
from ..models import Ingreso
from ..schemas import IngresoCreate
from ..crud import create_ingreso, list_ingresos_by_usuario

router = APIRouter(prefix="/ingresos", tags=["Ingresos"])


@router.post("/")
def crear_ingreso(data: IngresoCreate, session: Session = Depends(get_session)):
    ingreso = Ingreso(
        monto=data.monto,
        fecha=data.fecha,
        descripcion=data.descripcion,
        usuario_id=data.usuario_id
    )
    return create_ingreso(session, ingreso)


@router.get("/usuario/{usuario_id}")
def listar_ingresos(usuario_id: int, session: Session = Depends(get_session)):
    return list_ingresos_by_usuario(session, usuario_id)


@router.get("/{ingreso_id}")
def obtener_ingreso(ingreso_id: int, session: Session = Depends(get_session)):
    ingreso = session.get(Ingreso, ingreso_id)
    if not ingreso:
        raise HTTPException(404, "Ingreso no encontrado")
    return ingreso


@router.delete("/{ingreso_id}")
def eliminar_ingreso(ingreso_id: int, session: Session = Depends(get_session)):
    ingreso = session.get(Ingreso, ingreso_id)
    if not ingreso:
        raise HTTPException(404, "Ingreso no encontrado")
    session.delete(ingreso)
    session.commit()
    return {"message": "Ingreso eliminado correctamente"}
