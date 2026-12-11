# app.py - The Web API (Fraud Detection Version)

from fastapi import FastAPI
from optimizer import optimize_fraud_detection

app = FastAPI(title="Quantum Fraud Detection System")

@app.post("/detect-fraud")
def solve():
    # This triggers the quantum scissors to cut the web!
    answer = optimize_fraud_detection()
    return answer

@app.get("/")
def home():
    return {"message": "Quantum Fraud Detection Running - Use POST /detect-fraud"}