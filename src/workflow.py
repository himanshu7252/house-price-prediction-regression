from __future__ import annotations

import json

from src.config import (
    PROCESSED_DATA_PATH,
    RAW_DATA_PATH,
    SAMPLE_PREDICTION_PATH,
    ensure_project_directories,
)
from src.data_generator import generate_synthetic_housing_data
from src.predict import predict_house_price
from src.training import clean_housing_data, train_and_compare_models
from src.visualization import save_visualizations


def run_training_workflow(n_rows: int = 2500, random_state: int = 42) -> dict:
    ensure_project_directories()

    raw_data = generate_synthetic_housing_data(n_rows=n_rows, random_state=random_state)
    raw_data.to_csv(RAW_DATA_PATH, index=False)

    clean_data = clean_housing_data(raw_data)
    clean_data.to_csv(PROCESSED_DATA_PATH, index=False)

    artifact = train_and_compare_models(clean_data)
    generated_figures = save_visualizations(clean_data, artifact)

    sample_input = {
        "area_sqft": 1850,
        "bedrooms": 3,
        "bathrooms": 3,
        "location": "Tech Park",
        "property_age": 6,
        "parking_spaces": 2,
        "furnishing": "Semi-Furnished",
        "city_tier": "Tier 1",
        "distance_to_metro_km": 3.4,
        "has_garden": True,
        "has_security": True,
    }
    sample_prediction = predict_house_price(sample_input, artifact.model_bundle)
    sample_payload = {"input": sample_input, **sample_prediction}
    SAMPLE_PREDICTION_PATH.write_text(json.dumps(sample_payload, indent=2), encoding="utf-8")

    generated_files = [
        str(RAW_DATA_PATH),
        str(PROCESSED_DATA_PATH),
        str(SAMPLE_PREDICTION_PATH),
        *generated_figures,
    ]

    return {
        "dataset_rows": int(len(clean_data)),
        "best_model": artifact.best_model_name,
        "best_metrics": artifact.best_metrics,
        "sample_prediction": sample_prediction,
        "generated_files": generated_files,
    }

