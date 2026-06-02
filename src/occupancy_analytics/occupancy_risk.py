def occupancy_reason_codes(occupancy: dict) -> list:
    reasons = []
    if occupancy.get("property_distance_km", 0) >= 500:
        reasons.append("Subject property far from current residence")
    if occupancy.get("mailing_address_mismatch", 0) == 1:
        reasons.append("Mailing address mismatch")
    if occupancy.get("rental_listing_indicator", 0) == 1:
        reasons.append("Rental listing indicator")
    if occupancy.get("occupancy_risk_score", 0) >= 0.7:
        reasons.append("Elevated occupancy fraud risk")
    return reasons
