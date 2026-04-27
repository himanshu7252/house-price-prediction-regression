"use client";

import { useEffect, useState } from "react";

type MetadataResponse = {
  locations: string[];
  furnishing_options: string[];
  city_tiers: string[];
  example_request: PredictionPayload;
};

type PredictionPayload = {
  area_sqft: number;
  bedrooms: number;
  bathrooms: number;
  location: string;
  property_age: number;
  parking_spaces: number;
  furnishing: string;
  city_tier: string;
  distance_to_metro_km: number;
  has_garden: boolean;
  has_security: boolean;
};

type PredictionResponse = {
  predicted_price: number;
  best_model: string;
  currency: string;
  confidence_range: {
    lower: number;
    upper: number;
  };
};

const formatCurrency = (value: number) =>
  new Intl.NumberFormat("en-IN", {
    style: "currency",
    currency: "INR",
    maximumFractionDigits: 0,
  }).format(value);

const emptyPayload: PredictionPayload = {
  area_sqft: 1800,
  bedrooms: 3,
  bathrooms: 3,
  location: "Downtown",
  property_age: 5,
  parking_spaces: 2,
  furnishing: "Semi-Furnished",
  city_tier: "Tier 1",
  distance_to_metro_km: 3.5,
  has_garden: true,
  has_security: true,
};

export function PredictionForm({
  apiUrl,
  metadata,
}: {
  apiUrl: string;
  metadata: MetadataResponse | null;
}) {
  const [form, setForm] = useState<PredictionPayload>(emptyPayload);
  const [result, setResult] = useState<PredictionResponse | null>(null);
  const [error, setError] = useState<string>("");
  const [isSubmitting, setIsSubmitting] = useState(false);

  useEffect(() => {
    if (metadata?.example_request) {
      setForm(metadata.example_request);
    }
  }, [metadata]);

  const handleNumberChange = (field: keyof PredictionPayload, value: string) => {
    setForm((current) => ({
      ...current,
      [field]: Number(value),
    }));
  };

  const handleTextChange = (field: keyof PredictionPayload, value: string) => {
    setForm((current) => ({
      ...current,
      [field]: value,
    }));
  };

  const handleBooleanChange = (field: keyof PredictionPayload, value: boolean) => {
    setForm((current) => ({
      ...current,
      [field]: value,
    }));
  };

  const submitPrediction = async (event: React.FormEvent<HTMLFormElement>) => {
    event.preventDefault();
    setError("");
    setIsSubmitting(true);

    try {
      const response = await fetch(`${apiUrl}/predict`, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify(form),
      });

      if (!response.ok) {
        throw new Error("The API rejected the prediction request.");
      }

      const payload = (await response.json()) as PredictionResponse;
      setResult(payload);
    } catch (requestError) {
      setError(
        requestError instanceof Error
          ? requestError.message
          : "Prediction request failed."
      );
    } finally {
      setIsSubmitting(false);
    }
  };

  return (
    <section className="card prediction-card">
      <div className="section-heading">
        <h2>Predict a Property Price</h2>
        <p>Use realistic residential inputs to simulate a property valuation workflow.</p>
      </div>

      <form className="prediction-form" onSubmit={submitPrediction}>
        <label>
          Area (sq ft)
          <input
            min={300}
            type="number"
            value={form.area_sqft}
            onChange={(event) => handleNumberChange("area_sqft", event.target.value)}
          />
        </label>

        <label>
          Bedrooms
          <input
            min={1}
            type="number"
            value={form.bedrooms}
            onChange={(event) => handleNumberChange("bedrooms", event.target.value)}
          />
        </label>

        <label>
          Bathrooms
          <input
            min={1}
            type="number"
            value={form.bathrooms}
            onChange={(event) => handleNumberChange("bathrooms", event.target.value)}
          />
        </label>

        <label>
          Location
          <select
            value={form.location}
            onChange={(event) => handleTextChange("location", event.target.value)}
          >
            {(metadata?.locations ?? [form.location]).map((option) => (
              <option key={option} value={option}>
                {option}
              </option>
            ))}
          </select>
        </label>

        <label>
          Property Age (years)
          <input
            min={0}
            type="number"
            value={form.property_age}
            onChange={(event) => handleNumberChange("property_age", event.target.value)}
          />
        </label>

        <label>
          Parking Spaces
          <input
            min={0}
            type="number"
            value={form.parking_spaces}
            onChange={(event) => handleNumberChange("parking_spaces", event.target.value)}
          />
        </label>

        <label>
          Furnishing
          <select
            value={form.furnishing}
            onChange={(event) => handleTextChange("furnishing", event.target.value)}
          >
            {(metadata?.furnishing_options ?? [form.furnishing]).map((option) => (
              <option key={option} value={option}>
                {option}
              </option>
            ))}
          </select>
        </label>

        <label>
          City Tier
          <select
            value={form.city_tier}
            onChange={(event) => handleTextChange("city_tier", event.target.value)}
          >
            {(metadata?.city_tiers ?? [form.city_tier]).map((option) => (
              <option key={option} value={option}>
                {option}
              </option>
            ))}
          </select>
        </label>

        <label>
          Distance to Metro (km)
          <input
            min={0}
            step="0.1"
            type="number"
            value={form.distance_to_metro_km}
            onChange={(event) =>
              handleNumberChange("distance_to_metro_km", event.target.value)
            }
          />
        </label>

        <label className="toggle-row">
          <input
            checked={form.has_garden}
            type="checkbox"
            onChange={(event) => handleBooleanChange("has_garden", event.target.checked)}
          />
          Garden available
        </label>

        <label className="toggle-row">
          <input
            checked={form.has_security}
            type="checkbox"
            onChange={(event) => handleBooleanChange("has_security", event.target.checked)}
          />
          Gated or secured community
        </label>

        <button className="primary-button" disabled={isSubmitting} type="submit">
          {isSubmitting ? "Predicting..." : "Generate Price Prediction"}
        </button>
      </form>

      {error ? <p className="error-text">{error}</p> : null}

      {result ? (
        <div className="prediction-result">
          <span className="pill">Predicted Value</span>
          <h3>{formatCurrency(result.predicted_price)}</h3>
          <p>
            Best model used: <strong>{result.best_model}</strong>
          </p>
          <p>
            Expected range: {formatCurrency(result.confidence_range.lower)} to{" "}
            {formatCurrency(result.confidence_range.upper)}
          </p>
        </div>
      ) : null}
    </section>
  );
}

