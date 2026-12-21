from fastapi import FastAPI

from app.database import Base, engine
from app.models import Client, Order, Employee, Project, EmployeeProject
from app.api.routes.client import router as client_router
from app.api.routes.employee import router as employee_router
from app.api.routes.project import router as project_router
from app.api.routes.order import router as order_router
from app.api.routes.employee_project import router as assignment_router
from app.api.routes.auth import router as auth_router

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(client_router)
app.include_router(employee_router)
app.include_router(project_router)
app.include_router(order_router)
app.include_router(assignment_router)
app.include_router(auth_router)

@app.get("/")
def home():
    return {"message": "Bienvenue sur Company Manager"}


@app.get("/health")
def health_check():
    return {"status": "ok"}