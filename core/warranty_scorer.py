import pandas as pd

def score_warranty(offers_df: pd.DataFrame, target_months: int = 24) -> pd.DataFrame:
    if offers_df is None or offers_df.empty:
        return pd.DataFrame(columns=["supplier", "warranty_months", "warranty_ratio"])
    df = offers_df.copy()
    w = pd.to_numeric(df.get("warranty_months", 12), errors="coerce").fillna(12.0)
    df["warranty_months"] = w
    df["warranty_ratio"] = (w / max(float(target_months), 1.0)).round(2)
    return df[["supplier", "warranty_months", "warranty_ratio"]]
