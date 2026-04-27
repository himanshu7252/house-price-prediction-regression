from __future__ import annotations

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

from src.config import FIGURES_DIR, TARGET_COLUMN
from src.training import TrainingArtifact


sns.set_theme(style="whitegrid", palette="crest")


def save_visualizations(data_frame: pd.DataFrame, artifact: TrainingArtifact) -> list[str]:
    generated_files: list[str] = []

    plt.figure(figsize=(10, 6))
    sns.histplot(data_frame[TARGET_COLUMN], kde=True, bins=30, color="#145a7a")
    plt.title("House Price Distribution")
    plt.xlabel("Sale Price (INR)")
    plt.ylabel("Count")
    distribution_path = FIGURES_DIR / "price_distribution.png"
    plt.tight_layout()
    plt.savefig(distribution_path, dpi=200)
    plt.close()
    generated_files.append(str(distribution_path))

    numeric_columns = [
        "area_sqft",
        "bedrooms",
        "bathrooms",
        "property_age",
        "parking_spaces",
        "distance_to_metro_km",
        "has_garden",
        "has_security",
        TARGET_COLUMN,
    ]
    plt.figure(figsize=(11, 8))
    sns.heatmap(data_frame[numeric_columns].corr(), annot=True, fmt=".2f", cmap="YlGnBu")
    plt.title("Correlation Heatmap")
    heatmap_path = FIGURES_DIR / "correlation_heatmap.png"
    plt.tight_layout()
    plt.savefig(heatmap_path, dpi=200)
    plt.close()
    generated_files.append(str(heatmap_path))

    plt.figure(figsize=(10, 6))
    average_price = data_frame.groupby("location", as_index=False)[TARGET_COLUMN].mean()
    sns.barplot(data=average_price.sort_values(TARGET_COLUMN, ascending=False), x=TARGET_COLUMN, y="location")
    plt.title("Average Sale Price by Location")
    plt.xlabel("Average Sale Price (INR)")
    plt.ylabel("Location")
    location_path = FIGURES_DIR / "location_price_comparison.png"
    plt.tight_layout()
    plt.savefig(location_path, dpi=200)
    plt.close()
    generated_files.append(str(location_path))

    metrics_frame = pd.DataFrame(artifact.all_metrics).T.reset_index().rename(columns={"index": "model"})
    figure, axes = plt.subplots(1, 3, figsize=(15, 5))
    sns.barplot(data=metrics_frame, x="model", y="mae", ax=axes[0], color="#3b82f6")
    sns.barplot(data=metrics_frame, x="model", y="rmse", ax=axes[1], color="#16a34a")
    sns.barplot(data=metrics_frame, x="model", y="r2", ax=axes[2], color="#f97316")
    axes[0].set_title("MAE")
    axes[1].set_title("RMSE")
    axes[2].set_title("R2 Score")
    for axis in axes:
        axis.set_xlabel("")
        axis.tick_params(axis="x", rotation=15)
    comparison_path = FIGURES_DIR / "model_comparison.png"
    plt.tight_layout()
    plt.savefig(comparison_path, dpi=200)
    plt.close()
    generated_files.append(str(comparison_path))

    scatter_frame = artifact.predictions.sample(min(200, len(artifact.predictions)), random_state=42)
    plt.figure(figsize=(8, 8))
    sns.scatterplot(data=scatter_frame, x="actual_price", y="predicted_price", color="#9a3412", s=60)
    min_axis = min(scatter_frame["actual_price"].min(), scatter_frame["predicted_price"].min())
    max_axis = max(scatter_frame["actual_price"].max(), scatter_frame["predicted_price"].max())
    plt.plot([min_axis, max_axis], [min_axis, max_axis], linestyle="--", color="black")
    plt.title(f"Actual vs Predicted Prices ({artifact.best_model_name})")
    plt.xlabel("Actual Price (INR)")
    plt.ylabel("Predicted Price (INR)")
    scatter_path = FIGURES_DIR / "actual_vs_predicted.png"
    plt.tight_layout()
    plt.savefig(scatter_path, dpi=200)
    plt.close()
    generated_files.append(str(scatter_path))

    if artifact.feature_impact:
        impact_frame = pd.DataFrame(artifact.feature_impact)
        plt.figure(figsize=(10, 6))
        sns.barplot(data=impact_frame, x="importance", y="feature", color="#0f766e")
        plt.title("Top Feature Impact on House Price")
        plt.xlabel("Relative Importance (%)")
        plt.ylabel("Feature")
        impact_path = FIGURES_DIR / "feature_impact.png"
        plt.tight_layout()
        plt.savefig(impact_path, dpi=200)
        plt.close()
        generated_files.append(str(impact_path))

    return generated_files
