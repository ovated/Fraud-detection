import streamlit as st
import requests
from datetime import datetime

st.title("Fraud Detection Dashboard")

with st.form("input_form"):
    transaction_amount = st.number_input("Transaction Amount", min_value=0.0, step=1.0)
    transaction_type = st.selectbox("Transaction Type", ['payment', 'transfer', 'withdrawal', 'deposit'])
    device_type = st.selectbox("Device Type", ['mobile', 'desktop', 'atm'])
    location = st.selectbox("Location", ['Lagos', 'Port Harcourt', 'Ibadan', 'Abuja', 'Kano'])
    time_of_day = st.selectbox("Time of Day", ['morning', 'afternoon', 'evening', 'night'])
    day_of_week = st.selectbox("Day of Week", ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday'])
    is_foreign_transaction = st.selectbox("Is Foreign Transaction?", [True, False])
    is_high_risk_country = st.selectbox("Is High Risk Country?", [True, False])
    previous_fraud_flag = st.selectbox("Previous Fraud Flag?", [True, False])
    # transaction_time = st.datetime_input("Transaction Time", value=datetime.now())
    date = st.date_input("Transaction Date", value=datetime.now().date())
    time = st.time_input("Transaction Time", value=datetime.now().time())
    transaction_time = datetime.combine(date, time)
    risk_score = st.slider("Risk Score", 0.0, 1.0, 0.5, step=0.01)

    submit = st.form_submit_button("Submit")

if submit:
    input_data = {
        "transaction_amount": transaction_amount,
        "transaction_type": transaction_type,
        "device_type": device_type,
        "location": location,
        "time_of_day": time_of_day,
        "day_of_week": day_of_week,
        "is_foreign_transaction": is_foreign_transaction,
        "is_high_risk_country": is_high_risk_country,
        "previous_fraud_flag": previous_fraud_flag,
        "transaction_time": transaction_time.isoformat(),
        "risk_score": risk_score
    }

    response = requests.post("http://localhost:8000/predict", json=input_data)
    if response.status_code == 200:
        result = response.json()
        st.success(f"Fraud Probability: {result['probability']*100:.2f}%")
        st.write(f"Prediction: {'FRAUD' if result['prediction'] == 1 else 'Not Fraud'}")
    else:
        st.error(f"API Error: {response.status_code}")
        st.text(response.text)