from fastapi import FastAPI, Request
from pydantic import BaseModel
from sqlmodel import Session
from models import Prediction
from db import engine, create_db_and_tables
import pandas as pd
import os
from autogluon.tabular import TabularPredictor

app = FastAPI()

class PredictRequest(BaseModel):
    Age: float
    Anaemia: str
    CreatininePhosphokinase: float
    Diabetes: str
    EjectionFraction: float
    HighBloodPressure: str
    Platelets: float
    SerumCreatinine: float
    SerumSodium: float
    Sex: str
    Smoking: str
    Time: int

# load model
MODEL_PATH = os.path.join(os.path.dirname(__file__), "model", "autogluon_models")
predictor = TabularPredictor.load(MODEL_PATH)

@app.on_event("startup")
def on_startup():
    create_db_and_tables()

@app.get("/")
def root():
    return {"message": "Heart Failure Prediction API is running."}

@app.post("/predict")
async def predict(request: Request, body: PredictRequest):
    data = pd.DataFrame([body.dict()])
    prediction = predictor.predict(data)[0]

    # take IP and PORT
    client_host, client_port = request.client.host, request.client.port

    # Record
    pred = Prediction(
        **body.dict(),
        Prediction=str(prediction),
        ClientIP=client_host,
        ClientPort=client_port
    )
    with Session(engine) as session:
        session.add(pred)
        session.commit()

    return {"prediction": str(prediction)}