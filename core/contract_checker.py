import pandas as pd

def validate_tender_compliance(offers_df: pd.DataFrame, min_warranty_months: int = 12, max_delivery_weeks: int = 8, min_validity_days: int = 30) -> pd.DataFrame:
    if offers_df is None or offers_df.empty:
        return pd.DataFrame(columns=["supplier", "compliant", "issues"])
    rows = []
    for _, r in offers_df.iterrows():
        issues = []
        w = float(r.get("warranty_months", 0) or 0)
        d = float(r.get("delivery_weeks", 999) or 999)
        v = float(r.get("validity_days", 0) or 0)
        if w < min_warranty_months:
            issues.append(f"warranty<{min_warranty_months}m")
        if d > max_delivery_weeks:
            issues.append(f"delivery>{max_delivery_weeks}w")
        if v < min_validity_days:
            issues.append(f"validity<{min_validity_days}d")
        rows.append({"supplier": str(r.get("supplier", "")), "compliant": len(issues) == 0, "issues": ", ".join(issues) if issues else "OK"})
    return pd.DataFrame(rows)
