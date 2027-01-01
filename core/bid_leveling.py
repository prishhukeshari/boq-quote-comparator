import pandas as pd

def build_leveling_table(quotes_df: pd.DataFrame) -> pd.DataFrame:
    if quotes_df is None or quotes_df.empty:
        return pd.DataFrame(columns=["item_id", "supplier", "leveled_rate", "rank"])
    rate_col = "unit_rate" if "unit_rate" in quotes_df.columns else "rate"
    df = quotes_df.copy()
    df["leveled_rate"] = pd.to_numeric(df[rate_col], errors="coerce").fillna(0.0)
    adj = pd.to_numeric(df.get("adjustment", 0.0), errors="coerce").fillna(0.0)
    df["leveled_rate"] = (df["leveled_rate"] + adj).round(3)
    df["rank"] = df.groupby("item_id")["leveled_rate"].rank(method="min").astype(int)
    return df[["item_id", "supplier", "leveled_rate", "rank"]].sort_values(["item_id", "rank"]).reset_index(drop=True)
