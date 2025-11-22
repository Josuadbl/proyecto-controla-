from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session
from ..db import get_session
from ..models import Presupuesto
from ..schemas import PresupuestoCreate

router = APIRouter(prefix="/presupuestos", tags=["Presupuestos"])


@router.post("/")
def crear_presupuesto(data: PresupuestoCreate, session: Session = Depends(get_session)):
    presupuesto = Presupuesto(
        mes=data.mes,
        año=data.año,
        monto_limite=data.monto_limite,
        usuario_id=data.usuario_id
    )
    session.add(presupuesto)
    session.commit()
    session.refresh(presupuesto)
    return presupuesto


@router.get("/usuario/{usuario_id}")
def listar_presupuestos(usuario_id: int, session: Session = Depends(get_session)):
    return session.query(Presupuesto).filter(Presupuesto.usuario_id == usuario_id).all()


@router.get("/{presupuesto_id}")
def obtener_presupuesto(presupuesto_id: int, session: Session = Depends(get_session)):
    presupuesto = session.get(Presupuesto, presupuesto_id)
    if not presupuesto:
        raise HTTPException(404, "Presupuesto no encontrado")
    return presupuesto


@router.delete("/{presupuesto_id}")
def eliminar_presupuesto(presupuesto_id: int, session: Session = Depends(get_session)):
    presupuesto = session.get(Presupuesto, presupuesto_id)
    if not presupuesto:
        raise HTTPException(404, "Presupuesto no encontrado")
    session.delete(presupuesto)
    session.commit()
    return {"message": "Presupuesto eliminado correctamente"}
