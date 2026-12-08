from fastapi import FastAPI
from app.model import predict

app = FastAPI(title="ML Prediction Service")

@app.get("/")
def root():
    return {"message": "ML Prediction Service is running"}

@app.get("/predict/{value}")
def make_prediction(value: float):
    return {"input": value, "prediction": predict(value)}
