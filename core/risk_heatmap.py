def score_tender_risk(unquoted_pct: float, outlier_count: int, bond_expired: bool) -> dict:
    points = 0
    points += min(40, int(round(float(unquoted_pct) * 0.6)))
    points += min(35, int(outlier_count) * 7)
    points += 25 if bond_expired else 0
    level = "HIGH" if points >= 60 else ("MEDIUM" if points >= 30 else "LOW")
    return {"risk_points": min(100, points), "risk_level": level}
