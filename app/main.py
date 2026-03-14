from fastapi import FastAPI
from .routes import router

app = FastAPI(title="Adaptive Diagnostic Engine")

app.include_router(router)


@app.get("/")
def home():
    return {"message": "Adaptive Test Engine Running"}