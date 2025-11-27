from typing import Optional
from datetime import date
from sqlmodel import SQLModel


class RegisterUser(SQLModel):
    nombre_completo: str
    correo: str
    password: str


class UsuarioCreate(SQLModel):
    nombre_completo: str
    correo: str
    contraseña: str


class UsuarioRead(SQLModel):
    id: int
    nombre_completo: str
    correo: str
    tipo_usuario: Optional[str]
    fecha_registro: Optional[str]


class IngresoCreate(SQLModel):
    monto: float
    fecha: date
    descripcion: Optional[str] = None
    usuario_id: int


class GastoCreate(SQLModel):
    tipo_gasto: str
    monto: float
    fecha_creacion: date
    descripcion: Optional[str] = None
    usuario_id: int


class PresupuestoCreate(SQLModel):
    mes: int
    año: int
    monto_limite: float
    usuario_id: int


class MetaAhorroCreate(SQLModel):
    nombre_meta: str
    monto_objetivo: float
    monto_ahorrado: float = 0.0
    fecha_inicio: Optional[date] = None
    fecha_limite: Optional[date] = None
    usuario_id: int


class ReporteCreate(SQLModel):
    tipo: str
    fecha_generacion: date
    usuario_id: int
