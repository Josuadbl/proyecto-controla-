from fastapi import APIRouter, Depends
from sqlmodel import Session, select, func
from ..db import get_session
from ..models import Ingreso, Gasto

router = APIRouter(prefix="/reportes", tags=["Reportes"])


@router.get("/resumen/{usuario_id}")
def resumen_general(usuario_id: int, session: Session = Depends(get_session)):
    total_ingresos = session.exec(
        select(func.sum(Ingreso.monto)).where(Ingreso.usuario_id == usuario_id)
    ).first() or 0

    total_gastos = session.exec(
        select(func.sum(Gasto.monto)).where(Gasto.usuario_id == usuario_id)
    ).first() or 0

    balance = total_ingresos - total_gastos

    return {
        "total_ingresos": total_ingresos,
        "total_gastos": total_gastos,
        "balance": balance
    }
