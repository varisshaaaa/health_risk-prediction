from fastapi import FastAPI
from app.routes import router

app = FastAPI(title="Health Risk Prediction API")

app.include_router(router)

@app.get("/")
def root():
    return {"message": "Welcome to Health Risk Prediction API"}
