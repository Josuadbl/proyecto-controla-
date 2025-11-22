from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session
from ..db import get_session
from ..models import MetaAhorro
from ..schemas import MetaAhorroCreate

router = APIRouter(prefix="/metas", tags=["Metas de Ahorro"])


@router.post("/")
def crear_meta(data: MetaAhorroCreate, session: Session = Depends(get_session)):
    meta = MetaAhorro(
        nombre_meta=data.nombre_meta,
        monto_objetivo=data.monto_objetivo,
        monto_ahorrado=data.monto_ahorrado,
        fecha_inicio=data.fecha_inicio,
        fecha_limite=data.fecha_limite,
        usuario_id=data.usuario_id
    )
    session.add(meta)
    session.commit()
    session.refresh(meta)
    return meta


@router.get("/usuario/{usuario_id}")
def listar_metas(usuario_id: int, session: Session = Depends(get_session)):
    return session.query(MetaAhorro).filter(MetaAhorro.usuario_id == usuario_id).all()


@router.get("/{meta_id}")
def obtener_meta(meta_id: int, session: Session = Depends(get_session)):
    meta = session.get(MetaAhorro, meta_id)
    if not meta:
        raise HTTPException(404, "Meta no encontrada")
    return meta


@router.delete("/{meta_id}")
def eliminar_meta(meta_id: int, session: Session = Depends(get_session)):
    meta = session.get(MetaAhorro, meta_id)
    if not meta:
        raise HTTPException(404, "Meta no encontrada")
    session.delete(meta)
    session.commit()
    return {"message": "Meta eliminada correctamente"}
