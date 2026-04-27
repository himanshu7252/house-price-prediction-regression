from __future__ import annotations

from contextlib import asynccontextmanager

import pandas as pd
from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware

from src.config import (
    CITY_TIERS,
    FEATURE_COLUMNS,
    FURNISHING_OPTIONS,
    LOCATIONS,
    MODEL_BUNDLE_PATH,
    PROCESSED_DATA_PATH,
)
from src.predict import load_model_bundle, predict_house_price
from src.schemas import HouseFeatures
from src.workflow import run_training_workflow


model_bundle_cache: dict | None = None


def get_model_bundle() -> dict:
    global model_bundle_cache

    if model_bundle_cache is None:
        if not MODEL_BUNDLE_PATH.exists():
            run_training_workflow()
        model_bundle_cache = load_model_bundle()

    return model_bundle_cache


@asynccontextmanager
async def lifespan(_: FastAPI):
    get_model_bundle()
    yield


app = FastAPI(
    title="House Price Prediction API",
    description="Predicts synthetic residential property prices using regression models.",
    version="1.0.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://127.0.0.1:3000",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def root() -> dict:
    bundle = get_model_bundle()
    return {
        "message": "House Price Prediction API is running.",
        "best_model": bundle["best_model_name"],
        "docs_url": "/docs",
    }


@app.get("/health")
def health() -> dict:
    return {"status": "healthy"}


@app.get("/metadata")
def metadata() -> dict:
    return {
        "features": FEATURE_COLUMNS,
        "locations": LOCATIONS,
        "furnishing_options": FURNISHING_OPTIONS,
        "city_tiers": CITY_TIERS,
        "example_request": HouseFeatures.model_config["json_schema_extra"]["example"],
    }


@app.get("/model-metrics")
def model_metrics() -> dict:
    bundle = get_model_bundle()
    return {
        "best_model": bundle["best_model_name"],
        "best_metrics": bundle["best_metrics"],
        "all_metrics": bundle["metrics"],
    }


@app.get("/feature-impacts")
def feature_impacts() -> dict:
    bundle = get_model_bundle()
    return {"items": bundle["feature_impact"]}


@app.get("/sample-records")
def sample_records(limit: int = Query(5, ge=1, le=20)) -> dict:
    if not PROCESSED_DATA_PATH.exists():
        run_training_workflow()

    data_frame = pd.read_csv(PROCESSED_DATA_PATH)
    preview = data_frame.head(limit).to_dict(orient="records")
    return {"records": preview}


@app.post("/predict")
def predict(payload: HouseFeatures) -> dict:
    bundle = get_model_bundle()

    try:
        return predict_house_price(payload.model_dump(), bundle)
    except Exception as exc:  # pragma: no cover
        raise HTTPException(status_code=400, detail=f"Prediction failed: {exc}") from exc
