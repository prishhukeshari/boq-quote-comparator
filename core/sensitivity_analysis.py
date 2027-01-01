import pandas as pd
from core.commercial_eval import evaluate_commercial_offers

def run_weight_sensitivity(offers_df: pd.DataFrame) -> pd.DataFrame:
    if offers_df is None or offers_df.empty:
        return pd.DataFrame(columns=["scenario", "top_supplier", "top_score"])
    scenarios = {
        "Cost_Heavy": {"cost": 0.80, "commercial": 0.10, "delivery": 0.10},
        "Balanced": {"cost": 0.65, "commercial": 0.20, "delivery": 0.15},
        "Risk_Safe": {"cost": 0.45, "commercial": 0.30, "delivery": 0.25},
    }
    rows = []
    for name, w in scenarios.items():
        ev = evaluate_commercial_offers(offers_df, weights=w)
        top = ev.iloc[0]
        rows.append({"scenario": name, "top_supplier": str(top["supplier"]), "top_score": float(top["composite_score"])})
    return pd.DataFrame(rows)
