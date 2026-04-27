from __future__ import annotations

import numpy as np
import pandas as pd

from src.config import CITY_TIERS, FURNISHING_OPTIONS, LOCATIONS


LOCATION_PREMIUM = {
    "Downtown": 320000,
    "Suburban": 125000,
    "Riverside": 210000,
    "Tech Park": 285000,
    "Greenfield": 95000,
    "Old Town": 150000,
    "University District": 235000,
    "Airport Corridor": 175000,
}

CITY_TIER_MULTIPLIER = {"Tier 1": 1.22, "Tier 2": 1.0, "Tier 3": 0.78}
FURNISHING_BONUS = {
    "Unfurnished": 0,
    "Semi-Furnished": 55000,
    "Furnished": 110000,
}


def _inject_missing_values(
    data_frame: pd.DataFrame,
    columns: list[str],
    missing_ratio: float,
    random_state: int,
) -> pd.DataFrame:
    rng = np.random.default_rng(random_state)
    result = data_frame.copy()

    for column in columns:
        mask = rng.random(len(result)) < missing_ratio
        result.loc[mask, column] = np.nan

    return result


def generate_synthetic_housing_data(
    n_rows: int = 2500,
    random_state: int = 42,
) -> pd.DataFrame:
    rng = np.random.default_rng(random_state)

    location = rng.choice(
        LOCATIONS,
        size=n_rows,
        p=[0.14, 0.2, 0.12, 0.16, 0.12, 0.1, 0.1, 0.06],
    )
    city_tier = rng.choice(CITY_TIERS, size=n_rows, p=[0.45, 0.35, 0.2])
    furnishing = rng.choice(FURNISHING_OPTIONS, size=n_rows, p=[0.33, 0.42, 0.25])

    area_sqft = np.clip(rng.normal(1650, 520, size=n_rows), 450, 4200).round(0)
    bedrooms = np.clip(np.round(area_sqft / 520 + rng.normal(0.6, 0.7, size=n_rows)), 1, 6).astype(int)
    bathrooms = np.clip(bedrooms + rng.integers(-1, 2, size=n_rows), 1, 5).astype(int)
    property_age = np.clip(rng.normal(12, 8, size=n_rows), 0, 40).round(0)
    parking_spaces = np.clip(np.round(rng.normal(1.2, 0.8, size=n_rows)), 0, 4).astype(int)
    distance_to_metro_km = np.clip(rng.normal(5.5, 3.2, size=n_rows), 0.2, 28).round(1)
    has_garden = rng.choice([0, 1], size=n_rows, p=[0.62, 0.38])
    has_security = rng.choice([0, 1], size=n_rows, p=[0.28, 0.72])

    location_component = np.array([LOCATION_PREMIUM[item] for item in location], dtype=float)
    furnishing_component = np.array([FURNISHING_BONUS[item] for item in furnishing], dtype=float)
    city_multiplier = np.array([CITY_TIER_MULTIPLIER[item] for item in city_tier], dtype=float)

    base_price = (
        650000
        + area_sqft * 480
        + bedrooms * 145000
        + bathrooms * 90000
        + parking_spaces * 65000
        - property_age * 14000
        - distance_to_metro_km * 52000
        + has_garden * 180000
        + has_security * 95000
        + location_component
        + furnishing_component
    )

    premium_for_larger_homes = np.where(area_sqft > 2400, (area_sqft - 2400) * 150, 0)
    premium_for_new_homes = np.where(property_age < 5, 145000, 0)
    premium_for_family_layout = np.where((bedrooms >= 4) & (bathrooms >= 3), 175000, 0)

    noise = rng.normal(0, 170000, size=n_rows)
    sale_price = (
        (base_price + premium_for_larger_homes + premium_for_new_homes + premium_for_family_layout)
        * city_multiplier
        + noise
    )
    sale_price = np.maximum(sale_price, 900000).round(0)

    data_frame = pd.DataFrame(
        {
            "area_sqft": area_sqft,
            "bedrooms": bedrooms,
            "bathrooms": bathrooms,
            "location": location,
            "property_age": property_age,
            "parking_spaces": parking_spaces,
            "furnishing": furnishing,
            "city_tier": city_tier,
            "distance_to_metro_km": distance_to_metro_km,
            "has_garden": has_garden,
            "has_security": has_security,
            "sale_price": sale_price,
        }
    )

    data_frame = _inject_missing_values(
        data_frame,
        columns=["parking_spaces", "furnishing", "distance_to_metro_km"],
        missing_ratio=0.03,
        random_state=random_state,
    )

    duplicate_count = max(12, int(n_rows * 0.01))
    duplicates = data_frame.sample(n=duplicate_count, random_state=random_state)
    data_frame = pd.concat([data_frame, duplicates], ignore_index=True)

    return data_frame

