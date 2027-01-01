import pandas as pd
def evaluate_commercial_offers(offers_df: pd.DataFrame, weights: dict | None = None) -> pd.DataFrame:
    w = weights or {"cost":0.65,"commercial":0.20,"delivery":0.15}; df = offers_df.copy()
    for col, default in [("discount_pct",0.0),("freight",0.0),("tax_pct",0.0),("payment_days",30.0),("warranty_months",12.0),("delivery_weeks",4.0),("validity_days",30.0)]:
        if col not in df.columns: df[col] = default
        df[col] = pd.to_numeric(df[col], errors="coerce").fillna(default)
    df["base_price"] = pd.to_numeric(df["base_price"], errors="coerce").fillna(0.0)
    disc = df["base_price"]*(1.0 - df["discount_pct"].clip(0,90)/100.0)
    df["landed_cost"] = ((disc + df["freight"])*(1.0 + df["tax_pct"].clip(0,50)/100.0)).round(3)
    terms = (df["payment_days"].clip(0,90)/90.0)*40.0 + (df["warranty_months"].clip(0,36)/36.0)*35.0 + (df["validity_days"].clip(0,60)/60.0)*25.0
    max_w = max(float(df["delivery_weeks"].max()), 1.0)
    deliv = (1.0 - (df["delivery_weeks"]/max_w).clip(0,1))*100.0
    min_c = max(float(df["landed_cost"].min()), 1e-6)
    cost_s = (min_c/df["landed_cost"].replace(0, min_c)).clip(0,1)*100.0
    df["commercial_score"] = terms.round(1); df["composite_score"] = (cost_s*w["cost"] + terms*w["commercial"] + deliv*w["delivery"]).round(2)
    df["l_rank"] = df["landed_cost"].rank(method="min").astype(int); df["best_value_rank"] = df["composite_score"].rank(ascending=False, method="min").astype(int)
    return df.sort_values(["best_value_rank","landed_cost"]).reset_index(drop=True)
