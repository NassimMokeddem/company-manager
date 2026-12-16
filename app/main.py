from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def home():
    return {"message": "Bienvenue sur Company Manager"}


@app.get("/health")
def health_check():
    return {"status": "ok"}