import pandas as pd

def build_matrix_highlights(quotes_df: pd.DataFrame) -> pd.DataFrame:
    if quotes_df is None or quotes_df.empty:
        return pd.DataFrame(columns=["item_id", "supplier", "unit_rate", "badge"])
    rate_col = "unit_rate" if "unit_rate" in quotes_df.columns else "rate"
    df = quotes_df.copy()
    df[rate_col] = pd.to_numeric(df[rate_col], errors="coerce")
    mins = df.groupby("item_id")[rate_col].transform("min")
    meds = df.groupby("item_id")[rate_col].transform("median")

    def _badge(row):
        val = row[rate_col]
        if pd.isna(val):
            return "MISSING"
        if val <= row["_min"]:
            return "L1_BEST"
        if row["_med"] > 0 and val > row["_med"] * 1.25:
            return "HIGH_RISK"
        return "COMPETITIVE"

    df["_min"] = mins
    df["_med"] = meds
    df["badge"] = df.apply(_badge, axis=1)
    return df[["item_id", "supplier", rate_col, "badge"]].rename(columns={rate_col: "unit_rate"})
