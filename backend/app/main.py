# app/main.py

from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Bienvenue sur l'API Budget & Dépenses 🔐"}

@app.get("/status")
def read_status():
    return {"status": "OK", "version": "1.0"}
