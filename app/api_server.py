import uvicorn
from fastapi import FastAPI
from pydantic import BaseModel

import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from utils.util import predict_fraud

app = FastAPI()

class Transaction(BaseModel):
    transaction_amount: float
    transaction_type: str
    device_type: str
    location: str
    time_of_day: str
    day_of_week: str
    is_foreign_transaction: bool
    is_high_risk_country: bool
    previous_fraud_flag: bool
    transaction_time: str
    risk_score: float

@app.post("/predict")
def predict(transaction: Transaction):
    result = predict_fraud(transaction.dict())
    return result

if __name__ == "__main__":
    uvicorn.run("app.api_server:app", host="127.0.0.1", port=8000, reload=True)