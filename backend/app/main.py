from fastapi import FastAPI
from app.api import ingestion

app = FastAPI(title="Cement Fuel Optimizer API")

app.include_router(ingestion.router)

@app.get("/")
def home():
    return {"message": "Cement Fuel Optimizer API is running!"}
