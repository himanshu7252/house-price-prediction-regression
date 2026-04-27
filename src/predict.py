from __future__ import annotations

import joblib
import pandas as pd

from src.config import BOOLEAN_COLUMNS, MODEL_BUNDLE_PATH


def load_model_bundle() -> dict:
    return joblib.load(MODEL_BUNDLE_PATH)


def _prepare_input(features: dict) -> pd.DataFrame:
    frame = pd.DataFrame([features])
    for column in BOOLEAN_COLUMNS:
        if column in frame.columns:
            frame[column] = frame[column].astype(int)
    return frame


def predict_house_price(features: dict, model_bundle: dict | None = None) -> dict:
    bundle = model_bundle or load_model_bundle()
    prediction_frame = _prepare_input(features)
    predicted_price = float(bundle["pipeline"].predict(prediction_frame)[0])
    rmse = float(bundle["best_metrics"]["rmse"])

    return {
        "predicted_price": round(predicted_price, 2),
        "best_model": bundle["best_model_name"],
        "confidence_range": {
            "lower": round(max(predicted_price - rmse, 0), 2),
            "upper": round(predicted_price + rmse, 2),
        },
        "currency": "INR",
    }

