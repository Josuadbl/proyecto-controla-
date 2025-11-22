from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session
from ..db import get_session
from ..models import Gasto
from ..schemas import GastoCreate

router = APIRouter(prefix="/gastos", tags=["Gastos"])


@router.post("/")
def crear_gasto(data: GastoCreate, session: Session = Depends(get_session)):
    gasto = Gasto(
        tipo_gasto=data.tipo_gasto,
        monto=data.monto,
        fecha_creacion=data.fecha_creacion,
        descripcion=data.descripcion,
        usuario_id=data.usuario_id
    )
    session.add(gasto)
    session.commit()
    session.refresh(gasto)
    return gasto


@router.get("/usuario/{usuario_id}")
def listar_gastos(usuario_id: int, session: Session = Depends(get_session)):
    return session.query(Gasto).filter(Gasto.usuario_id == usuario_id).all()


@router.get("/{gasto_id}")
def obtener_gasto(gasto_id: int, session: Session = Depends(get_session)):
    gasto = session.get(Gasto, gasto_id)
    if not gasto:
        raise HTTPException(404, "Gasto no encontrado")
    return gasto


@router.delete("/{gasto_id}")
def eliminar_gasto(gasto_id: int, session: Session = Depends(get_session)):
    gasto = session.get(Gasto, gasto_id)
    if not gasto:
        raise HTTPException(404, "Gasto no encontrado")
    session.delete(gasto)
    session.commit()
    return {"message": "Gasto eliminado correctamente"}
