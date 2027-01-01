import pandas as pd

def flag_expiring_quotes(offers_df: pd.DataFrame, min_days: int = 15) -> pd.DataFrame:
    if offers_df is None or offers_df.empty:
        return pd.DataFrame(columns=["supplier", "validity_days", "expiring_soon"])
    df = offers_df.copy()
    days = pd.to_numeric(df.get("validity_days", 30), errors="coerce").fillna(30.0)
    return pd.DataFrame({
        "supplier": df.get("supplier", pd.Series("", index=df.index)).astype(str),
        "validity_days": days,
        "expiring_soon": days < float(min_days),
    })
