import pandas as pd

def flag_rate_jumps(quotes_df: pd.DataFrame, max_jump_pct: float = 20.0) -> pd.DataFrame:
    if quotes_df is None or quotes_df.empty:
        return pd.DataFrame(columns=["item_id", "supplier", "jump_pct", "flagged"])
    rate_col = "unit_rate" if "unit_rate" in quotes_df.columns else "rate"
    df = quotes_df.copy()
    df[rate_col] = pd.to_numeric(df[rate_col], errors="coerce").fillna(0.0)
    med = df.groupby("item_id")[rate_col].transform("median").replace(0, float("nan"))
    df["jump_pct"] = (((df[rate_col] - med) / med) * 100.0).round(2).fillna(0.0)
    df["flagged"] = df["jump_pct"].abs() > float(max_jump_pct)
    return df[["item_id", "supplier", "jump_pct", "flagged"]]
