import pandas as pd

def score_payment_terms(offers_df: pd.DataFrame) -> pd.DataFrame:
    if offers_df is None or offers_df.empty:
        return pd.DataFrame(columns=["supplier", "payment_days", "terms_tier"])
    df = offers_df.copy()
    df["payment_days"] = pd.to_numeric(df.get("payment_days", 30), errors="coerce").fillna(30.0)
    df["terms_tier"] = df["payment_days"].apply(
        lambda d: "FAVORABLE" if d >= 60 else ("STANDARD" if d >= 30 else "TIGHT")
    )
    return df[["supplier", "payment_days", "terms_tier"]]
