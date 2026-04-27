from __future__ import annotations

import json
from dataclasses import dataclass

import joblib
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import RandomForestRegressor

from src.config import (
    BOOLEAN_COLUMNS,
    CATEGORICAL_COLUMNS,
    FEATURE_COLUMNS,
    METRICS_PATH,
    MODEL_BUNDLE_PATH,
    NUMERIC_COLUMNS,
    PREDICTIONS_PATH,
    TARGET_COLUMN,
)


@dataclass
class TrainingArtifact:
    best_model_name: str
    best_metrics: dict[str, float]
    all_metrics: dict[str, dict[str, float]]
    predictions: pd.DataFrame
    feature_impact: list[dict[str, float | str]]
    model_bundle: dict


def clean_housing_data(data_frame: pd.DataFrame) -> pd.DataFrame:
    cleaned = data_frame.copy()
    cleaned = cleaned.drop_duplicates().reset_index(drop=True)

    for column in CATEGORICAL_COLUMNS:
        cleaned[column] = cleaned[column].apply(lambda value: value.strip() if isinstance(value, str) else value)
        cleaned[column] = cleaned[column].replace("", np.nan).astype(object)

    for column in BOOLEAN_COLUMNS:
        cleaned[column] = cleaned[column].fillna(0).astype(int)

    numeric_columns = [column for column in FEATURE_COLUMNS + [TARGET_COLUMN] if column not in CATEGORICAL_COLUMNS]
    for column in numeric_columns:
        cleaned[column] = pd.to_numeric(cleaned[column], errors="coerce")

    cleaned["area_sqft"] = cleaned["area_sqft"].clip(lower=300)
    cleaned["bedrooms"] = cleaned["bedrooms"].clip(lower=1, upper=8)
    cleaned["bathrooms"] = cleaned["bathrooms"].clip(lower=1, upper=6)
    cleaned["property_age"] = cleaned["property_age"].clip(lower=0, upper=60)
    cleaned["parking_spaces"] = cleaned["parking_spaces"].clip(lower=0, upper=5)
    cleaned["distance_to_metro_km"] = cleaned["distance_to_metro_km"].clip(lower=0, upper=40)
    cleaned[TARGET_COLUMN] = cleaned[TARGET_COLUMN].clip(lower=500000)

    return cleaned


def build_preprocessor() -> ColumnTransformer:
    numeric_transformer = Pipeline(
        steps=[
            ("imputer", SimpleImputer(strategy="median")),
            ("scaler", StandardScaler()),
        ]
    )
    categorical_transformer = Pipeline(
        steps=[
            ("imputer", SimpleImputer(strategy="most_frequent")),
            ("encoder", OneHotEncoder(handle_unknown="ignore")),
        ]
    )

    return ColumnTransformer(
        transformers=[
            ("numeric", numeric_transformer, NUMERIC_COLUMNS),
            ("categorical", categorical_transformer, CATEGORICAL_COLUMNS),
        ]
    )


def get_regression_models() -> dict[str, object]:
    return {
        "Linear Regression": LinearRegression(),
        "Decision Tree Regressor": DecisionTreeRegressor(max_depth=10, min_samples_leaf=5, random_state=42),
        "Random Forest Regressor": RandomForestRegressor(
            n_estimators=300,
            max_depth=14,
            min_samples_split=4,
            min_samples_leaf=2,
            random_state=42,
            n_jobs=1,
        ),
    }


def calculate_metrics(y_true: pd.Series, y_pred: np.ndarray) -> dict[str, float]:
    rmse = float(np.sqrt(mean_squared_error(y_true, y_pred)))
    return {
        "mae": float(mean_absolute_error(y_true, y_pred)),
        "rmse": rmse,
        "r2": float(r2_score(y_true, y_pred)),
    }


def _base_feature_name(transformed_name: str) -> str:
    for column in NUMERIC_COLUMNS:
        if transformed_name == f"numeric__{column}":
            return column

    for column in CATEGORICAL_COLUMNS:
        prefix = f"categorical__{column}_"
        if transformed_name.startswith(prefix):
            return column

    return transformed_name


def _extract_feature_impact(pipeline: Pipeline) -> list[dict[str, float | str]]:
    preprocessor = pipeline.named_steps["preprocessor"]
    model = pipeline.named_steps["model"]
    feature_names = preprocessor.get_feature_names_out()

    if hasattr(model, "feature_importances_"):
        raw_importance = np.asarray(model.feature_importances_, dtype=float)
    elif hasattr(model, "coef_"):
        raw_importance = np.abs(np.asarray(model.coef_, dtype=float))
    else:
        return []

    aggregated: dict[str, float] = {}
    for transformed_name, score in zip(feature_names, raw_importance, strict=True):
        base_name = _base_feature_name(transformed_name)
        aggregated[base_name] = aggregated.get(base_name, 0.0) + float(score)

    total = sum(aggregated.values()) or 1.0
    ranked = sorted(aggregated.items(), key=lambda item: item[1], reverse=True)
    return [
        {"feature": name, "importance": round((score / total) * 100, 2)}
        for name, score in ranked[:10]
    ]


def train_and_compare_models(data_frame: pd.DataFrame) -> TrainingArtifact:
    features = data_frame[FEATURE_COLUMNS]
    target = data_frame[TARGET_COLUMN]

    X_train, X_test, y_train, y_test = train_test_split(
        features,
        target,
        test_size=0.2,
        random_state=42,
    )

    model_scores: dict[str, dict[str, float]] = {}
    trained_pipelines: dict[str, Pipeline] = {}

    for model_name, model in get_regression_models().items():
        pipeline = Pipeline(
            steps=[
                ("preprocessor", build_preprocessor()),
                ("model", model),
            ]
        )
        pipeline.fit(X_train, y_train)
        predictions = pipeline.predict(X_test)
        model_scores[model_name] = calculate_metrics(y_test, predictions)
        trained_pipelines[model_name] = pipeline

    best_model_name = max(
        model_scores,
        key=lambda name: (model_scores[name]["r2"], -model_scores[name]["rmse"]),
    )
    best_pipeline = trained_pipelines[best_model_name]
    best_predictions = best_pipeline.predict(X_test)
    best_metrics = model_scores[best_model_name]

    predictions_frame = pd.DataFrame(
        {
            "actual_price": y_test.values,
            "predicted_price": best_predictions,
        }
    )
    predictions_frame["absolute_error"] = (
        predictions_frame["actual_price"] - predictions_frame["predicted_price"]
    ).abs()
    predictions_frame = predictions_frame.sort_values("absolute_error", ascending=False).reset_index(drop=True)
    predictions_frame.to_csv(PREDICTIONS_PATH, index=False)

    feature_impact = _extract_feature_impact(best_pipeline)

    model_bundle = {
        "best_model_name": best_model_name,
        "pipeline": best_pipeline,
        "metrics": model_scores,
        "best_metrics": best_metrics,
        "feature_impact": feature_impact,
        "feature_columns": FEATURE_COLUMNS,
        "target_column": TARGET_COLUMN,
    }
    joblib.dump(model_bundle, MODEL_BUNDLE_PATH)

    metrics_payload = {
        "best_model": best_model_name,
        "best_metrics": best_metrics,
        "model_scores": model_scores,
        "feature_impact": feature_impact,
        "train_rows": int(len(X_train)),
        "test_rows": int(len(X_test)),
    }
    METRICS_PATH.write_text(json.dumps(metrics_payload, indent=2), encoding="utf-8")

    return TrainingArtifact(
        best_model_name=best_model_name,
        best_metrics=best_metrics,
        all_metrics=model_scores,
        predictions=predictions_frame,
        feature_impact=feature_impact,
        model_bundle=model_bundle,
    )
