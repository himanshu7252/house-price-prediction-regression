"use client";

import { useEffect, useState } from "react";

import { FeatureImpactChart } from "../components/FeatureImpactChart";
import { MetricCards } from "../components/MetricCards";
import { PredictionForm } from "../components/PredictionForm";

type MetricsResponse = {
  best_model: string;
  best_metrics: {
    mae: number;
    rmse: number;
    r2: number;
  };
};

type FeatureImpact = {
  feature: string;
  importance: number;
};

type SampleRecord = {
  area_sqft: number;
  bedrooms: number;
  bathrooms: number;
  location: string;
  city_tier: string;
  furnishing: string;
  sale_price: number;
};

type MetadataResponse = {
  locations: string[];
  furnishing_options: string[];
  city_tiers: string[];
  example_request: {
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
};

const apiUrl = process.env.NEXT_PUBLIC_API_URL ?? "http://127.0.0.1:8000";

const formatCurrency = (value: number) =>
  new Intl.NumberFormat("en-IN", {
    style: "currency",
    currency: "INR",
    maximumFractionDigits: 0,
  }).format(value);

export default function Home() {
  const [metrics, setMetrics] = useState<MetricsResponse | null>(null);
  const [impacts, setImpacts] = useState<FeatureImpact[]>([]);
  const [records, setRecords] = useState<SampleRecord[]>([]);
  const [metadata, setMetadata] = useState<MetadataResponse | null>(null);
  const [status, setStatus] = useState("Connecting to FastAPI backend...");

  useEffect(() => {
    const loadDashboardData = async () => {
      try {
        const [metricsResponse, impactsResponse, recordsResponse, metadataResponse] =
          await Promise.all([
            fetch(`${apiUrl}/model-metrics`),
            fetch(`${apiUrl}/feature-impacts`),
            fetch(`${apiUrl}/sample-records?limit=5`),
            fetch(`${apiUrl}/metadata`),
          ]);

        if (
          !metricsResponse.ok ||
          !impactsResponse.ok ||
          !recordsResponse.ok ||
          !metadataResponse.ok
        ) {
          throw new Error("Dashboard could not load API data.");
        }

        const metricsPayload = (await metricsResponse.json()) as MetricsResponse;
        const impactsPayload = (await impactsResponse.json()) as { items: FeatureImpact[] };
        const recordsPayload = (await recordsResponse.json()) as { records: SampleRecord[] };
        const metadataPayload = (await metadataResponse.json()) as MetadataResponse;

        setMetrics(metricsPayload);
        setImpacts(impactsPayload.items);
        setRecords(recordsPayload.records);
        setMetadata(metadataPayload);
        setStatus("Live API connection established.");
      } catch (error) {
        setStatus(
          error instanceof Error
            ? error.message
            : "Unable to connect to the backend right now."
        );
      }
    };

    void loadDashboardData();
  }, []);

  return (
    <main className="page-shell">
      <section className="hero-panel">
        <div>
          <span className="eyebrow">Regression + API + Dashboard</span>
          <h1>House Price Prediction Studio</h1>
          <p className="hero-copy">
            This mini-dashboard simulates how a property portal or valuation team can
            estimate residential sale prices using engineered housing features.
          </p>
        </div>
        <div className="hero-status">
          <span className="pill">Backend Status</span>
          <p>{status}</p>
        </div>
      </section>

      <MetricCards metrics={metrics} />

      <section className="content-grid">
        <PredictionForm apiUrl={apiUrl} metadata={metadata} />
        <FeatureImpactChart items={impacts} />
      </section>

      <section className="card">
        <div className="section-heading">
          <h2>Sample Processed Records</h2>
          <p>These rows come from the cleaned synthetic dataset used during model training.</p>
        </div>
        <div className="table-shell">
          <table>
            <thead>
              <tr>
                <th>Area</th>
                <th>Bed</th>
                <th>Bath</th>
                <th>Location</th>
                <th>Tier</th>
                <th>Furnishing</th>
                <th>Sale Price</th>
              </tr>
            </thead>
            <tbody>
              {records.map((record, index) => (
                <tr key={`${record.location}-${index}`}>
                  <td>{record.area_sqft}</td>
                  <td>{record.bedrooms}</td>
                  <td>{record.bathrooms}</td>
                  <td>{record.location}</td>
                  <td>{record.city_tier}</td>
                  <td>{record.furnishing}</td>
                  <td>{formatCurrency(record.sale_price)}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </section>
    </main>
  );
}

