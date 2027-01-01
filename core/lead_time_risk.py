import pandas as pd

def flag_delivery_risks(offers_df: pd.DataFrame, max_weeks: float = 6.0) -> pd.DataFrame:
    if offers_df is None or offers_df.empty:
        return pd.DataFrame(columns=["supplier", "delivery_weeks", "delay_risk"])
    df = offers_df.copy()
    df["delivery_weeks"] = pd.to_numeric(df.get("delivery_weeks", 4), errors="coerce").fillna(4.0)
    df["delay_risk"] = df["delivery_weeks"].apply(
        lambda w: "HIGH" if w > max_weeks * 1.25 else ("MEDIUM" if w > max_weeks else "LOW")
    )
    return df[["supplier", "delivery_weeks", "delay_risk"]]
