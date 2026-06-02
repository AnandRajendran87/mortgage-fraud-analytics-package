from src.inference.score_application import reason_codes

def test_income_variance_reason_code():
    reasons = reason_codes({
        "income_variance_score": 0.9,
        "document_anomaly_score": 0.1,
        "occupancy_risk_score": 0.1,
        "property_distance_km": 10,
        "graph_community_risk_score": 0.1,
        "application_edit_count": 1
    })
    assert "Declared income inconsistent with verification data" in reasons
