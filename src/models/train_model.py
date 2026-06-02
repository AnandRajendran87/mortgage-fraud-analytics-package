import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report
import joblib
from src.features.build_features import build_features

DATA_PATH = "data/sample/sample_mortgage_applications.csv"
MODEL_PATH = "src/models/mortgage_fraud_model.joblib"

FEATURES = [
    "loan_amount", "income_variance_score", "document_anomaly_score",
    "ocr_mismatch_score", "employment_verification_risk_score",
    "bank_statement_consistency_score", "occupancy_risk_score",
    "property_distance_km", "broker_risk_score", "graph_community_risk_score",
    "application_edit_count", "document_replacement_count",
    "high_income_variance_flag", "document_anomaly_flag", "occupancy_risk_flag",
    "high_graph_risk_flag", "high_application_edit_flag"
]

def train():
    df = build_features(pd.read_csv(DATA_PATH))
    X = df[FEATURES]
    y = df["fraud_label"]
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.30, random_state=42
    )
    model = RandomForestClassifier(n_estimators=200, random_state=42, class_weight="balanced")
    model.fit(X_train, y_train)
    print(classification_report(y_test, model.predict(X_test), zero_division=0))
    joblib.dump(model, MODEL_PATH)

if __name__ == "__main__":
    train()
