# Fraud Detection

## Project Overview

This project aims to predict high-risk or fraudulent transactions based on structured data from financial operations. It leverages a variety of supervised learning algorithms with an emphasis on interpretability and recall.

## Data Preprocessing

The dataset includes fields like:
- `transaction_type`, `device_type`, `location`, `time_of_day`
- `is_foreign_transaction`, `is_high_risk_country`, `previous_fraud_flag`
- `transaction_time`, `label_code`

Performed the following:
- Converted `transaction_time` to datetime
- Checked for and handled missing values
- Cast binary flags to integers
- Used one-hot encoding for categorical variables

## Feature Engineering Approach

From `transaction_time`, we derived:
- `hour`
- `week_of_year`
- `is_weekday`
- `day_of_week`
- `time_of_day` (morning, afternoon, evening, night)

These engineered features capture temporal fraud patterns and behavioral insights.

## Model Selection and Training Strategy

Multiple classifiers were evaluated:
- Decision Tree
- Random Forest
- Logistic Regression
- XGBoost, LightGBM, CatBoost
- AdaBoost, GradientBoosting, Naive Bayes

**Evaluation Metric:** Recall score, due to the critical need to catch fraudulent cases.

**Final Model:** `DecisionTreeClassifier` was chosen for its strong recall and interpretability.

## Temporal Analysis Results

Derived time features (like `hour`, `week_of_year`, `is_weekday`) helped uncover:
- Higher fraud rates during off-business hours
- Weekly trends around holidays or system resets

These features significantly boosted model performance.

## Imbalance Handling Strategy

The dataset showed significant class imbalance. We used:
- **SMOTE (Synthetic Minority Over-sampling Technique)** to generate synthetic examples of the minority (fraud) class
- Applied SMOTE only on training data to avoid data leakage

## Explainability Insights

We used:
- **Decision Tree plots** to show the hierarchy of feature decisions
- **SHAP (SHapley Additive exPlanations)** values to visualize the contribution of each feature to the prediction of fraud

These tools improve stakeholder trust and model transparency.

## Deployment Instructions

### Create and activate a virtual environment
```bash
python -m venv .venv
```

### Install dependencies
Ensure you are in the virtual environment you created.
```bash
pip install -r requirements.txt
```

### Run the API (FastAPI)
From the root of the project:
```bash
python app/api_server.py
```
This starts the API on http://127.0.0.1:8000


### Run the Streamlit Dashboard
From the root of the project:
```bash
streamlit run app/streamlit_app.py
```
Then open: http://localhost:8501


### Assumptions and Limitations

- Model performance is optimized for recall, which may slightly lower precision.

- SHAP explanations are based on the trained DecisionTreeClassifier, which may not generalize well to more complex relationships.