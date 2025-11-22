from typing import Optional, List
from datetime import date
from sqlmodel import SQLModel, Field, Relationship


# ------------------------------------------------------
# USUARIO
# ------------------------------------------------------

class Usuario(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    nombre_completo: str
    correo: str = Field(index=True, unique=True)
    contraseña: str
    tipo_usuario: Optional[str] = "estandar"
    fecha_registro: Optional[str] = None

    ingresos: List["Ingreso"] = Relationship(back_populates="usuario")
    gastos: List["Gasto"] = Relationship(back_populates="usuario")
    presupuestos: List["Presupuesto"] = Relationship(back_populates="usuario")
    metas: List["MetaAhorro"] = Relationship(back_populates="usuario")
    reportes: List["Reporte"] = Relationship(back_populates="usuario")


# ------------------------------------------------------
# INGRESO
# ------------------------------------------------------
class Ingreso(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    monto: float
    fecha: date
    descripcion: Optional[str] = None

    usuario_id: Optional[int] = Field(default=None, foreign_key="usuario.id")
    usuario: Optional[Usuario] = Relationship(back_populates="ingresos")


# ------------------------------------------------------
# GASTO
# ------------------------------------------------------
class Gasto(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    tipo_gasto: str
    monto: float
    fecha_creacion: date
    descripcion: Optional[str] = None

    usuario_id: Optional[int] = Field(default=None, foreign_key="usuario.id")
    usuario: Optional[Usuario] = Relationship(back_populates="gastos")


# ------------------------------------------------------
# PRESUPUESTO
# ------------------------------------------------------
class Presupuesto(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    mes: int
    año: int
    monto_limite: float

    usuario_id: Optional[int] = Field(default=None, foreign_key="usuario.id")
    usuario: Optional[Usuario] = Relationship(back_populates="presupuestos")


# ------------------------------------------------------
# META DE AHORRO
# ------------------------------------------------------
class MetaAhorro(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    nombre_meta: str
    monto_objetivo: float
    monto_ahorrado: float = 0.0
    fecha_inicio: Optional[date] = None
    fecha_limite: Optional[date] = None

    usuario_id: Optional[int] = Field(default=None, foreign_key="usuario.id")
    usuario: Optional[Usuario] = Relationship(back_populates="metas")


# ------------------------------------------------------
# REPORTE
# ------------------------------------------------------
class Reporte(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    tipo: str
    fecha_generacion: date

    usuario_id: Optional[int] = Field(default=None, foreign_key="usuario.id")
    usuario: Optional[Usuario] = Relationship(back_populates="reportes")
