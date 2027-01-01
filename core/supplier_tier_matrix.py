import pandas as pd

def assign_supplier_tiers(score_df: pd.DataFrame) -> pd.DataFrame:
    if score_df is None or score_df.empty:
        return pd.DataFrame(columns=["supplier", "score", "tier"])
    out = score_df.copy()
    s = pd.to_numeric(out.get("score", 0), errors="coerce").fillna(0.0)
    out["tier"] = s.apply(lambda v: "TIER_1" if v >= 85 else ("TIER_2" if v >= 65 else "TIER_3"))
    return out
