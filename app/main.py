from fastapi import FastAPI

from app.database import Base, engine
from app.models.client import Client
from app.models.order import Order

Base.metadata.create_all(bind=engine)

app = FastAPI()


@app.get("/")
def home():
    return {"message": "Bienvenue sur Company Manager"}


@app.get("/health")
def health_check():
    return {"status": "ok"}