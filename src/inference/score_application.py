import joblib
import pandas as pd
from src.features.build_features import build_features

FEATURES = [
    "loan_amount", "income_variance_score", "document_anomaly_score",
    "ocr_mismatch_score", "employment_verification_risk_score",
    "bank_statement_consistency_score", "occupancy_risk_score",
    "property_distance_km", "broker_risk_score", "graph_community_risk_score",
    "application_edit_count", "document_replacement_count",
    "high_income_variance_flag", "document_anomaly_flag", "occupancy_risk_flag",
    "high_graph_risk_flag", "high_application_edit_flag"
]

def reason_codes(application: dict) -> list:
    reasons = []
    if application.get("income_variance_score", 0) >= 0.7:
        reasons.append("Declared income inconsistent with verification data")
    if application.get("document_anomaly_score", 0) >= 0.7:
        reasons.append("Suspicious document formatting or metadata")
    if application.get("occupancy_risk_score", 0) >= 0.7:
        reasons.append("Elevated occupancy fraud risk")
    if application.get("property_distance_km", 0) >= 500:
        reasons.append("Subject property far from current residence")
    if application.get("graph_community_risk_score", 0) >= 0.7:
        reasons.append("High-risk borrower, broker, or property network")
    if application.get("application_edit_count", 0) >= 4:
        reasons.append("Frequent application modifications")
    return reasons

def score_application(application: dict, model_path: str = "src/models/mortgage_fraud_model.joblib") -> dict:
    model = joblib.load(model_path)
    df = build_features(pd.DataFrame([application]))
    probability = float(model.predict_proba(df[FEATURES])[0][1])
    if probability >= 0.80:
        decision = "ENHANCED_REVIEW_OR_SUSPEND"
    elif probability >= 0.50:
        decision = "REQUEST_ADDITIONAL_VERIFICATION"
    else:
        decision = "PROCEED_WITH_UNDERWRITING"
    return {
        "mortgage_fraud_probability": round(probability, 4),
        "decision": decision,
        "reason_codes": reason_codes(application)
    }
