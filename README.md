## Controla+ – Backend del Sistema de Gestión Financiera Personal

Este proyecto corresponde al backend de Controla+, una aplicación diseñada para ayudar a los usuarios a gestionar sus finanzas personales mediante el registro de ingresos, gastos, metas de ahorro, presupuestos y generación de reportes.

El backend está desarrollado con FastAPI, utiliza SQLite como base de datos local y está organizado de manera modular para facilitar su mantenimiento y escalabilidad.

## Integrantes del equipo

- Josua Bolivar
- Juliana Ríos
- María José Gómez

## Tecnologías utilizadas

Python 3.12
FastAPI
SQLModel (ORM)
Uvicorn
Passlib (bcrypt) – manejo de contraseñas
Base de datos
SQLite (Local)

## Herramientas adicionales

Postman (pruebas de API)
Visual Studio Code
Swagger UI

## Estructura del proyecto

Controla+/
│── app/
│   ├── main.py
│   ├── db.py
│   ├── models.py
│   ├── schemas.py
│   ├── crud.py
│   ├── auth.py
│   ├── deps.py
│   ├── __init__.py
│   ├── db.sqlite
│   └── routers/
│        ├── users.py
│        ├── auth.py
│        ├── ingresos.py
│        ├── gastos.py
│        ├── metas.py
│        ├── presupuestos.py
│        └── reportes.py
│
├── requirements.txt
└── README.md

## Módulos principales del backend
Usuarios

Registro
Consulta por ID

Ingresos

Crear ingreso
Listar ingresos por usuario
Obtener ingreso
Eliminar ingreso

Gastos

Crear gasto
Listar gastos por usuario
Obtener gasto
Eliminar gasto

Presupuestos

Crear presupuesto mensual
Obtener presupuesto por usuario
Eliminar

Metas de ahorro

Registrar meta
Obtener lista de metas por usuario
Eliminar

Reportes

Resumen financiero global del usuario