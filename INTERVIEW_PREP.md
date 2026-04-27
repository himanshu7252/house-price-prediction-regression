# Interview Preparation

## 1. Explain the project in one line

I built an end-to-end regression system that predicts house sale prices from synthetic housing features, exposes predictions through FastAPI, and visualizes insights in a Next.js dashboard.

## 2. Why did you use synthetic data?

I did not have access to private enterprise real estate records, so I created a realistic synthetic dataset with domain-inspired pricing rules. This let me demonstrate the full machine learning workflow legally and transparently.

## 3. Why is this a regression problem?

Because the target variable is a continuous number, not a category. We are predicting sale price, which can take many numeric values.

## 4. Which models did you use?

- Linear Regression
- Decision Tree Regressor
- Random Forest Regressor

## 5. Why compare multiple models?

Different models capture different relationships:

- Linear Regression is simple and interpretable
- Decision Tree captures non-linear splits
- Random Forest usually improves stability and performance by combining many trees

## 6. What metrics did you use and why?

- MAE: average absolute prediction error
- RMSE: penalizes larger prediction errors more strongly
- R2: explains how much variance in price the model captures

## 7. Why use pipelines?

Pipelines ensure preprocessing and modeling happen consistently during training and inference. They also reduce data leakage risk and make deployment easier.

## 8. How did you handle categorical features?

I used one-hot encoding for `location`, `furnishing`, and `city_tier`.

## 9. How did you handle missing values?

- Median imputation for numeric features
- Most-frequent imputation for categorical features

## 10. What features had strong influence on price?

In this project, area, location, city tier, bathrooms, and distance to metro are among the strongest drivers because the synthetic pricing logic was designed to reflect those real estate behaviors.

## 11. What are the limitations?

- The dataset is synthetic, so it does not reflect one real city perfectly
- External market shocks are not modeled
- Macroeconomic variables are not included
- The project estimates price but does not optimize for interpretability beyond feature impact

## 12. How would you improve it?

- Add a public housing dataset for comparison
- Try XGBoost or Gradient Boosting
- Use SHAP for deeper explainability
- Add model monitoring and retraining schedule
- Deploy on Render, Railway, or Azure

## 13. How is FastAPI used here?

FastAPI serves model predictions through REST endpoints, making the trained model reusable for frontend apps, Postman, or other systems.

## 14. Why add a dashboard?

The dashboard helps non-technical users interact with the project visually. It makes the project easier to demonstrate on GitHub and during interviews.

## 15. Strong closing answer for interviews

This project shows that I can take a business problem, convert it into a machine learning regression task, build a clean pipeline, compare models, evaluate performance, expose predictions through an API, and present the results in a simple product-like interface.

