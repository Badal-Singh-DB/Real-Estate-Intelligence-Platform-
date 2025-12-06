
from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional
import time

app = FastAPI(
    title="Real Estate Prediction Service",
    description="FastAPI microservice that predicts real estate prices.",
    version="0.1.0",
)


class PredictionRequest(BaseModel):
    area_sqft: float
    bhk: int
    bathrooms: int
    location_score: float
    age_years: float
    city: Optional[str] = "Bangalore"


class PredictionResponse(BaseModel):
    price_lakhs: float
    model_version: str = "v0.1-demo"
    latency_ms: float


def simple_demo_model(payload: PredictionRequest) -> float:
    """A tiny hand-written 'model' just for demo purposes."""
    base = 25.0  # base price in lakhs
    price = (
        base
        + 0.02 * payload.area_sqft
        + 5.0 * payload.bhk
        + 3.0 * payload.bathrooms
        + 8.0 * payload.location_score
        - 0.3 * payload.age_years
    )
    return max(price, 5.0)


@app.get("/health")
def health():
    return {"status": "ok", "service": "prediction-service"}


@app.post("/predict", response_model=PredictionResponse)
def predict(req: PredictionRequest):
    start = time.time()
    price = simple_demo_model(req)
    latency_ms = (time.time() - start) * 1000.0
    return PredictionResponse(price_lakhs=round(price, 2), latency_ms=round(latency_ms, 2))
