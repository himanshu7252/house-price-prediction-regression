# House Price Prediction using Regression Models

An end-to-end student portfolio project that predicts house sale prices from property and location features, exposes a FastAPI inference API, and visualizes model behavior in a Next.js mini-dashboard.

## 1. Project Explanation

### What is house price prediction?

House price prediction is the process of estimating the likely selling price of a residential property based on its characteristics such as area, bedrooms, bathrooms, location, furnishing status, property age, parking, and nearby infrastructure.

### Simple explanation

Think of it like a smart calculator for homes. Instead of guessing the value of a property manually, we feed house details into a machine learning model and it estimates the price by learning patterns from past housing records.

### Technical explanation

From a machine learning perspective, house price prediction is a supervised regression problem:

- Inputs: numerical and categorical housing features
- Target: continuous variable representing sale price
- Learning task: map input variables to a numeric price estimate
- Output: predicted house value with model evaluation metrics such as MAE, RMSE, and R2

### What problem does it solve?

- Reduces manual overpricing and underpricing
- Speeds up valuation for property listings
- Helps compare similar homes objectively
- Supports lending and risk analysis in mortgage decisions
- Improves decision-making for buyers, sellers, brokers, and investors

### Why it is important in real estate

Real estate pricing is influenced by many variables at the same time. A model helps combine those factors consistently, especially when markets are large and listings change quickly.

### How industry uses it

- Real estate companies use it for internal valuation support
- Property portals use it for price suggestion tools
- Banks use it during mortgage and collateral assessment
- Investors use it to spot undervalued or premium locations
- Brokers use it to justify listing prices to clients

### Who benefits?

- Buyers: compare asking price with estimated fair price
- Sellers: set competitive listing values
- Brokers: support advisory conversations with data
- Loan companies: reduce risk in collateral evaluation

### Workflow

`housing data -> preprocessing -> feature engineering -> regression model -> price prediction -> business insights`

## 2. Tech Stack Options

| Option | Level | Tools | Models | Expected Output |
|---|---|---|---|---|
| A | Easy | Python, Pandas, NumPy, Matplotlib, Scikit-learn | Linear Regression | Basic training script, plots, and price prediction |
| B | Intermediate | Python, Pandas, NumPy, Matplotlib, Seaborn, Scikit-learn, FastAPI | Linear Regression, Decision Tree Regressor, Random Forest Regressor | Strong portfolio project with API, evaluation, and visual outputs |
| C | Advanced | Python, Scikit-learn, XGBoost, FastAPI, Next.js, Docker, SHAP | Random Forest, XGBoost, ensemble models | Deployment-ready full-stack ML app with advanced explainability |

### Best option for students

**Option B is the best choice** because it balances learning value, project depth, and implementation difficulty.

- It is beginner-friendly but still looks industry-oriented
- It teaches data cleaning, EDA, regression, APIs, and dashboards
- It is realistic for GitHub proof of work without needing enterprise data

This repository implements **Option B**, with a lightweight Next.js dashboard added for extra portfolio value.

## 3. Project Architecture

### Input features

- `area_sqft`
- `bedrooms`
- `bathrooms`
- `location`
- `property_age`
- `parking_spaces`
- `furnishing`
- `city_tier`
- `distance_to_metro_km`
- `has_garden`
- `has_security`

### Text-based architecture diagram

```text
                +------------------------------+
                |  Synthetic / Public Housing  |
                |            Dataset           |
                +---------------+--------------+
                                |
                                v
                +------------------------------+
                |   Data Cleaning & Validation |
                | missing values, duplicates,  |
                | data types, outlier clipping |
                +---------------+--------------+
                                |
                                v
                +------------------------------+
                | Feature Engineering Pipeline |
                | encoding + scaling + split   |
                +---------------+--------------+
                                |
                                v
                +------------------------------+
                | Regression Models            |
                | Linear, Decision Tree, RF    |
                +---------------+--------------+
                                |
                                v
                +------------------------------+
                | Evaluation Layer             |
                | MAE, RMSE, R2, comparison    |
                +---------------+--------------+
                                |
                +---------------+----------------------+
                |                                      |
                v                                      v
    +---------------------------+          +---------------------------+
    | FastAPI Inference API     |          | Saved Outputs            |
    | /predict /metrics /docs   |          | charts, metrics, model   |
    +-------------+-------------+          +-------------+-------------+
                  |                                      |
                  v                                      v
         +-----------------------+             +----------------------+
         | Next.js Dashboard     |             | GitHub Portfolio     |
         | form + metrics + UI   |             | README + screenshots |
         +-----------------------+             +----------------------+
```

### Data flow explanation

1. Housing data is generated or loaded.
2. Raw records are cleaned by removing duplicates and standardizing values.
3. Numerical features are scaled and missing values are handled.
4. Categorical features are encoded using one-hot encoding.
5. Multiple regression models are trained and compared.
6. The best model is saved and exposed through FastAPI.
7. The dashboard reads API metrics, prediction results, and feature importance.

## 4. Implementation Plan

| Phase | What to do | Why | Expected output | Common mistakes |
|---|---|---|---|---|
| 1. Setup | Create project folders and install tools | Keep work organized | Ready environment | Skipping virtual environment |
| 2. Dataset loading or creation | Generate synthetic housing data | No private company data needed | CSV dataset | Unrealistic feature ranges |
| 3. Data cleaning | Handle nulls, duplicates, types | Bad data hurts model quality | Clean dataset | Dropping too much data blindly |
| 4. EDA | Explore price trends and correlations | Understand drivers of price | Histograms, heatmap, comparisons | Jumping to modeling too early |
| 5. Feature engineering | Encode categories and scale numerics | Models need machine-readable inputs | Preprocessing pipeline | Data leakage from fitting on full dataset |
| 6. Model training | Train linear, tree, and forest models | Compare simple vs non-linear behavior | Trained models | Using only one model |
| 7. Model evaluation | Measure MAE, RMSE, and R2 | Validate prediction quality | Metrics table | Looking only at accuracy-like numbers |
| 8. Price prediction | Test with new property input | Simulate business usage | Sample prediction | Wrong input schema |
| 9. Visualization | Save charts for GitHub proof | Makes work easier to explain | PNG charts in outputs | Forgetting to save plots |
| 10. GitHub upload | Push code, README, screenshots | Build portfolio credibility | Public repository | Weak commit history |

## 5. Folder Structure

```text
House-Price-Prediction/
|
|-- data/
|   |-- raw/
|   `-- processed/
|-- notebooks/
|-- src/
|-- models/
|-- outputs/
|   `-- figures/
|-- images/
|-- dashboard/
|-- README.md
|-- INTERVIEW_PREP.md
|-- DAY_WISE_PROOF_PLAN.md
|-- SCREENSHOT_CHECKLIST.md
|-- requirements.txt
`-- main.py
```

### Folder purpose

- `data/`: raw and cleaned CSV files
- `notebooks/`: notebook-based exploration if you want to add Jupyter work later
- `src/`: Python source code for generation, training, prediction, API, and plots
- `models/`: saved model bundle
- `outputs/`: metrics, predictions, and saved graphs
- `images/`: images you want to embed in README
- `dashboard/`: Next.js frontend
- `main.py`: project runner

## 6. Installation Guide

### Python setup

Use Python 3.11+ if possible.

### Windows

```bash
python -m venv .venv
.venv\Scripts\activate
pip install --upgrade pip
pip install -r requirements.txt
```

### macOS or Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
```

### Dashboard setup

```bash
cd dashboard
npm install
copy .env.local.example .env.local
```

On macOS or Linux, use:

```bash
cp .env.local.example .env.local
```

## 7. Full Project Code Summary

This repository already includes:

- synthetic dataset generation
- cleaning and preprocessing pipeline
- Linear Regression, Decision Tree Regressor, and Random Forest Regressor
- model comparison using MAE, RMSE, and R2
- saved test predictions
- chart generation
- FastAPI inference API
- Next.js mini-dashboard

### Important files

- [main.py](/D:/IIP_Projects/HousePricePredictionusingRegressionModels/main.py)
- [src/data_generator.py](/D:/IIP_Projects/HousePricePredictionusingRegressionModels/src/data_generator.py)
- [src/training.py](/D:/IIP_Projects/HousePricePredictionusingRegressionModels/src/training.py)
- [src/api.py](/D:/IIP_Projects/HousePricePredictionusingRegressionModels/src/api.py)
- [dashboard/src/app/page.tsx](/D:/IIP_Projects/HousePricePredictionusingRegressionModels/dashboard/src/app/page.tsx)

## 8. Virtual Simulation

This project simulates a realistic real estate price estimation system:

1. Synthetic house data is generated with market-like patterns.
2. Premium locations receive higher base prices.
3. More area, bedrooms, bathrooms, parking, security, and garden access increase price.
4. Higher property age and longer distance to metro reduce price.
5. The model learns these relationships from historical records.
6. A user enters new property details through the dashboard or API.
7. The model returns a predicted sale price and estimated range.
8. Charts show price distribution, correlation, model comparison, and feature impact.

### What to upload on GitHub

- dataset preview screenshot
- EDA graphs
- model comparison chart
- actual vs predicted chart
- feature impact chart
- terminal run output
- API Swagger docs screenshot
- dashboard screenshot

## 9. How to Run the Project

### Step 1: Train the models and generate outputs

```bash
python main.py
```

### Expected terminal output

You should see a summary like:

```text
House Price Prediction workflow completed successfully.
Rows used for training: 2500+
Best model: <selected best model>
R2 score: 0.xx
MAE: xxxxx.xx
RMSE: xxxxx.xx
Sample predicted price: INR x,xxx,xxx
```

### Step 2: Start the FastAPI backend

```bash
uvicorn src.api:app --reload
```

### Step 3: Open API docs

Visit: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

### Step 4: Start the dashboard

```bash
cd dashboard
npm install
npm run dev
```

Visit: [http://localhost:3000](http://localhost:3000)

### Generated output files

- `data/raw/synthetic_housing_data.csv`
- `data/processed/clean_housing_data.csv`
- `models/house_price_model_bundle.joblib`
- `outputs/model_metrics.json`
- `outputs/test_predictions.csv`
- `outputs/sample_prediction.json`
- `outputs/figures/*.png`

## Current Run Results

The current verified run in this workspace selected **Linear Regression** as the best model on the synthetic dataset.

| Metric | Value |
|---|---|
| MAE | 173,840.44 |
| RMSE | 221,317.53 |
| R2 | 0.9276 |

### Sample prediction result

- Input profile: `1850 sq ft`, `3 bedrooms`, `3 bathrooms`, `Tech Park`, `Tier 1`
- Predicted price: `INR 3,414,347`
- Confidence-style range: `INR 3,193,029 to INR 3,635,665`

## Visual Results

### Price distribution

![Price Distribution](outputs/figures/price_distribution.png)

### Correlation heatmap

![Correlation Heatmap](outputs/figures/correlation_heatmap.png)

### Location price comparison

![Location Price Comparison](outputs/figures/location_price_comparison.png)

### Model comparison

![Model Comparison](outputs/figures/model_comparison.png)

### Actual vs predicted

![Actual vs Predicted](outputs/figures/actual_vs_predicted.png)

### Feature impact

![Feature Impact](outputs/figures/feature_impact.png)

## 10. GitHub Upload Steps

### Best repository name

`house-price-prediction-regression`

### Repository description

`End-to-end house price prediction project using regression models, FastAPI, and Next.js dashboard with synthetic housing data.`

### Suggested GitHub tags

- `machine-learning`
- `data-science`
- `regression`
- `fastapi`
- `nextjs`
- `housing-price-prediction`
- `portfolio-project`
- `student-project`

### Git commands

```bash
git init
git add .
git commit -m "Initial commit: setup house price prediction project"
git branch -M main
git remote add origin https://github.com/your-username/house-price-prediction-regression.git
git push -u origin main
```

### Good commit messages

- `Add synthetic housing dataset generator`
- `Implement regression training and evaluation pipeline`
- `Build FastAPI price prediction API`
- `Add Next.js dashboard for prediction and feature impact`
- `Write README, interview prep, and screenshot guide`

## 11. README Sections for Recruiters

Recruiters usually scan these first:

- project overview
- business problem
- dataset source
- models used
- evaluation results
- visuals
- API screenshots
- dashboard screenshots
- how to run

This README is already structured for that.

## 12. Proof Building Strategy

See [DAY_WISE_PROOF_PLAN.md](/D:/IIP_Projects/HousePricePredictionusingRegressionModels/DAY_WISE_PROOF_PLAN.md).

## 13. Screenshots and Outputs

See [SCREENSHOT_CHECKLIST.md](/D:/IIP_Projects/HousePricePredictionusingRegressionModels/SCREENSHOT_CHECKLIST.md).

## API Endpoints

| Endpoint | Method | Purpose |
|---|---|---|
| `/` | GET | Quick API status |
| `/health` | GET | Health check |
| `/metadata` | GET | Feature options for UI |
| `/model-metrics` | GET | Best model and evaluation metrics |
| `/feature-impacts` | GET | Top feature importance values |
| `/sample-records` | GET | Preview processed dataset |
| `/predict` | POST | Predict house price from input features |

## Example prediction request

```json
{
  "area_sqft": 1850,
  "bedrooms": 3,
  "bathrooms": 3,
  "location": "Tech Park",
  "property_age": 6,
  "parking_spaces": 2,
  "furnishing": "Semi-Furnished",
  "city_tier": "Tier 1",
  "distance_to_metro_km": 3.4,
  "has_garden": true,
  "has_security": true
}
```

## Learning Outcomes

After completing this project, you can confidently explain:

- regression problem statements
- synthetic data simulation
- preprocessing with pipelines
- one-hot encoding and scaling
- model comparison with MAE, RMSE, and R2
- how APIs expose ML models
- how dashboards consume ML outputs
- how to package a project for GitHub and interviews

## Interview Preparation

See [INTERVIEW_PREP.md](/D:/IIP_Projects/HousePricePredictionusingRegressionModels/INTERVIEW_PREP.md).
