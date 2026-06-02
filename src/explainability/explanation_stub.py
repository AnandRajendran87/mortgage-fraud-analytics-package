def explain_mortgage_risk(application: dict) -> dict:
    return {
        "explanation_type": "reason_code_and_feature_attribution_stub",
        "features_reviewed": list(application.keys()),
        "note": "Replace with SHAP or another approved explainability method."
    }
