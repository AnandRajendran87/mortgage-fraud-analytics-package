import pandas as pd

def build_features(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df["high_income_variance_flag"] = (df["income_variance_score"] >= 0.7).astype(int)
    df["document_anomaly_flag"] = (df["document_anomaly_score"] >= 0.7).astype(int)
    df["occupancy_risk_flag"] = (df["occupancy_risk_score"] >= 0.7).astype(int)
    df["high_graph_risk_flag"] = (df["graph_community_risk_score"] >= 0.7).astype(int)
    df["high_application_edit_flag"] = (df["application_edit_count"] >= 4).astype(int)
    return df
