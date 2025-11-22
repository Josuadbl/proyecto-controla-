from .routers import auth
from fastapi import FastAPI
from .db import init_db
from .routers import users, ingresos, gastos, presupuestos, metas, reportes

app = FastAPI(title="Controla+")

app.include_router(users.router)
app.include_router(ingresos.router)
app.include_router(gastos.router)
app.include_router(presupuestos.router)
app.include_router(metas.router)
app.include_router(reportes.router)
app.include_router(auth.router)


@app.on_event("startup")
def on_startup():
    init_db()


@app.get("/")
def root():
    return {"message": "Controla+ Backend activo"}

