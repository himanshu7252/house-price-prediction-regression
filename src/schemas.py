from pydantic import BaseModel, Field


class HouseFeatures(BaseModel):
    area_sqft: float = Field(..., ge=300, le=6000, description="Built-up area in square feet.")
    bedrooms: int = Field(..., ge=1, le=8, description="Number of bedrooms.")
    bathrooms: int = Field(..., ge=1, le=6, description="Number of bathrooms.")
    location: str = Field(..., description="Micro-market or locality bucket.")
    property_age: float = Field(..., ge=0, le=60, description="Age of the property in years.")
    parking_spaces: int = Field(..., ge=0, le=5, description="Number of parking spaces.")
    furnishing: str = Field(..., description="Furnishing level of the property.")
    city_tier: str = Field(..., description="Tier 1, Tier 2, or Tier 3 city classification.")
    distance_to_metro_km: float = Field(..., ge=0, le=40, description="Distance to metro or transit in km.")
    has_garden: bool = Field(..., description="Whether the property has a garden or open green patch.")
    has_security: bool = Field(..., description="Whether the property is inside a secure complex or gated society.")

    model_config = {
        "json_schema_extra": {
            "example": {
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
        }
    }

