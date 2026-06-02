def document_reason_codes(document: dict) -> list:
    reasons = []
    if document.get("document_anomaly_score", 0) >= 0.7:
        reasons.append("Suspicious document formatting or metadata")
    if document.get("ocr_mismatch_score", 0) >= 0.7:
        reasons.append("OCR extraction inconsistency")
    if document.get("paystub_consistency_score", 1) <= 0.4:
        reasons.append("Pay stub consistency concern")
    if document.get("bank_statement_consistency_score", 1) <= 0.4:
        reasons.append("Bank statement consistency concern")
    return reasons
