from fastapi import FastAPI
from pydantic import BaseModel
from src.inference.score_application import score_application

app = FastAPI(title="Mortgage Fraud Analytics API")

class MortgageApplication(BaseModel):
    loan_amount: float
    income_variance_score: float
    document_anomaly_score: float
    ocr_mismatch_score: float
    employment_verification_risk_score: float
    bank_statement_consistency_score: float
    occupancy_risk_score: float
    property_distance_km: float
    broker_risk_score: float
    graph_community_risk_score: float
    application_edit_count: int
    document_replacement_count: int

@app.get("/")
def health_check():
    return {"status": "ok", "service": "mortgage-fraud-analytics"}

@app.post("/score-application")
def score(application: MortgageApplication):
    return score_application(application.model_dump())
