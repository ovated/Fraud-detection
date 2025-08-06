import joblib
import pandas as pd

# Load model and encoder
model = joblib.load("models/ml/dt_model_v1.pkl")
encoder = joblib.load("models/encoders/ohe_encoder.pkl")

categorical_cols = [
    'transaction_type',
    'device_type',
    'location',
    'time_of_day',
    'day_of_week'
]

numerical_cols = [
    'transaction_amount',
    'is_foreign_transaction',
    'is_high_risk_country',
    'previous_fraud_flag',
    'risk_score',
    'hour',
    'week_of_year',
    'is_weekday'
]

def preprocess_input(data: dict):
    df = pd.DataFrame([data])

    # Convert transaction_time to datetime
    df['transaction_time'] = pd.to_datetime(df['transaction_time'])

    # Create new features
    df['hour'] = df['transaction_time'].dt.hour
    df['week_of_year'] = df['transaction_time'].dt.isocalendar().week
    df['is_weekday'] = df['transaction_time'].dt.dayofweek < 5
    df['is_weekday'] = df['is_weekday'].astype(int)

    # Drop timestamp
    df = df.drop(columns=['transaction_time'])

    # Encode categorical
    encoded_df = pd.DataFrame(
        encoder.transform(df[categorical_cols]),
        columns=encoder.get_feature_names_out(categorical_cols),
        index=df.index
    )

    final_df = pd.concat([df[numerical_cols], encoded_df], axis=1)
    return final_df.astype('float32')

def predict_fraud(input_data: dict):
    processed = preprocess_input(input_data)
    prediction = model.predict(processed)[0]
    proba = model.predict_proba(processed)[0][1]
    return {"prediction": int(prediction), "probability": round(proba, 4)}
