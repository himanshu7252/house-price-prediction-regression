from pathlib import Path


ROOT_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT_DIR / "data"
RAW_DATA_PATH = DATA_DIR / "raw" / "synthetic_housing_data.csv"
PROCESSED_DATA_PATH = DATA_DIR / "processed" / "clean_housing_data.csv"
MODELS_DIR = ROOT_DIR / "models"
MODEL_BUNDLE_PATH = MODELS_DIR / "house_price_model_bundle.joblib"
OUTPUTS_DIR = ROOT_DIR / "outputs"
FIGURES_DIR = OUTPUTS_DIR / "figures"
METRICS_PATH = OUTPUTS_DIR / "model_metrics.json"
PREDICTIONS_PATH = OUTPUTS_DIR / "test_predictions.csv"
SAMPLE_PREDICTION_PATH = OUTPUTS_DIR / "sample_prediction.json"

LOCATIONS = [
    "Downtown",
    "Suburban",
    "Riverside",
    "Tech Park",
    "Greenfield",
    "Old Town",
    "University District",
    "Airport Corridor",
]

FURNISHING_OPTIONS = ["Unfurnished", "Semi-Furnished", "Furnished"]
CITY_TIERS = ["Tier 1", "Tier 2", "Tier 3"]

FEATURE_COLUMNS = [
    "area_sqft",
    "bedrooms",
    "bathrooms",
    "location",
    "property_age",
    "parking_spaces",
    "furnishing",
    "city_tier",
    "distance_to_metro_km",
    "has_garden",
    "has_security",
]

TARGET_COLUMN = "sale_price"
BOOLEAN_COLUMNS = ["has_garden", "has_security"]
CATEGORICAL_COLUMNS = ["location", "furnishing", "city_tier"]
NUMERIC_COLUMNS = [
    "area_sqft",
    "bedrooms",
    "bathrooms",
    "property_age",
    "parking_spaces",
    "distance_to_metro_km",
    "has_garden",
    "has_security",
]


def ensure_project_directories() -> None:
    for directory in [
        DATA_DIR / "raw",
        DATA_DIR / "processed",
        MODELS_DIR,
        OUTPUTS_DIR,
        FIGURES_DIR,
        ROOT_DIR / "images",
        ROOT_DIR / "notebooks",
    ]:
        directory.mkdir(parents=True, exist_ok=True)

