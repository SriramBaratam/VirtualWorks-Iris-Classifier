"""FastAPI inference service for the Task 6 educational ML model."""
from pathlib import Path
from typing import Dict
import joblib
import pandas as pd
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field, ConfigDict

from .train_model import train_and_save

BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "champion_model.joblib"

# Recreate the saved artifact if it is not present (e.g. fresh clone).
if not MODEL_PATH.exists():
    train_and_save()
ARTIFACT = joblib.load(MODEL_PATH)
MODEL = ARTIFACT["model"]
FEATURE_NAMES = ARTIFACT["feature_names"]

app = FastAPI(
    title="Task 6 — Real-Time ML Inference API",
    description=(
        "Educational REST API for a scikit-learn classification pipeline. "
        "The example dataset concerns breast-cancer measurements; this API "
        "is not a medical device and must not be used for diagnosis."
    ),
    version="1.0.0",
)


class PredictionRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")
    features: Dict[str, float] = Field(
        ...,
        description="Feature name/value pairs. Supply every required model feature.",
    )


class PredictionResponse(BaseModel):
    prediction: int
    predicted_class: str
    probabilities: Dict[str, float]
    model_version: str
    disclaimer: str


@app.get("/")
def root():
    return {
        "message": "Task 6 ML inference API is running.",
        "docs": "/docs",
        "health": "/health",
    }


@app.get("/health")
def health():
    return {"status": "ok", "model_loaded": MODEL is not None}


@app.get("/features")
def features():
    return {"required_features": FEATURE_NAMES, "count": len(FEATURE_NAMES)}


@app.post("/predict", response_model=PredictionResponse)
def predict(request: PredictionRequest):
    received = set(request.features)
    required = set(FEATURE_NAMES)
    missing = sorted(required - received)
    extra = sorted(received - required)
    if missing or extra:
        raise HTTPException(
            status_code=422,
            detail={"message": "Feature names do not match the model schema.",
                    "missing_features": missing, "unexpected_features": extra},
        )

    try:
        row = pd.DataFrame(
            [[float(request.features[name]) for name in FEATURE_NAMES]],
            columns=FEATURE_NAMES,
        )
        if not all(pd.notna(row.iloc[0])):
            raise ValueError("All feature values must be finite numbers.")
        if not all(abs(value) != float("inf") for value in row.iloc[0]):
            raise ValueError("Infinite values are not accepted.")

        prediction = int(MODEL.predict(row)[0])
        probability_values = MODEL.predict_proba(row)[0]
        probabilities = {
            "benign": float(probability_values[0]),
            "malignant": float(probability_values[1]),
        }
        return PredictionResponse(
            prediction=prediction,
            predicted_class=ARTIFACT["classes"][prediction],
            probabilities=probabilities,
            model_version="1.0.0",
            disclaimer="Educational demo only; not for medical diagnosis or treatment.",
        )
    except HTTPException:
        raise
    except Exception as exc:
        raise HTTPException(status_code=400, detail=f"Could not process input: {exc}") from exc
