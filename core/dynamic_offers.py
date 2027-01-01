import pandas as pd

def build_offers_from_quotes(quotes_df: pd.DataFrame) -> pd.DataFrame:
    if quotes_df is None or quotes_df.empty:
        return pd.DataFrame(columns=["supplier", "base_price", "discount_pct", "payment_days", "warranty_months", "delivery_weeks", "validity_days"])
    df = quotes_df.copy()
    sup_col = "supplier" if "supplier" in df.columns else ("vendor" if "vendor" in df.columns else df.columns[0])
    qty = pd.to_numeric(df.get("qty", 1), errors="coerce").fillna(1.0)
    rate_col = "unit_rate" if "unit_rate" in df.columns else ("rate" if "rate" in df.columns else None)
    rates = pd.to_numeric(df[rate_col], errors="coerce").fillna(0.0) if rate_col else pd.Series(0.0, index=df.index)
    df["_line_total"] = qty * rates
    grouped = df.groupby(sup_col, dropna=False)["_line_total"].sum().reset_index().rename(columns={sup_col: "supplier", "_line_total": "base_price"})
    grouped["discount_pct"] = 0.0
    grouped["payment_days"] = 30.0
    grouped["warranty_months"] = 12.0
    grouped["delivery_weeks"] = 4.0
    grouped["validity_days"] = 30.0
    return grouped
