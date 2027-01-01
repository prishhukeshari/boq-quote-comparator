import pandas as pd

def score_suppliers(quotes_df: pd.DataFrame, anomalies_df: pd.DataFrame | None = None) -> pd.DataFrame:
    if quotes_df is None or quotes_df.empty:
        return pd.DataFrame(columns=["supplier", "quotes_count", "anomaly_count", "risk_score", "tier"])
    base = quotes_df.groupby("supplier", dropna=False).size().rename("quotes_count").reset_index()
    if anomalies_df is not None and not anomalies_df.empty:
        bad = anomalies_df[anomalies_df["anomaly_flag"] != "OK"].groupby("supplier").size().rename("anomaly_count")
        base = base.merge(bad, on="supplier", how="left")
    else:
        base["anomaly_count"] = 0
    base["anomaly_count"] = base["anomaly_count"].fillna(0).astype(int)
    base["risk_score"] = ((base["anomaly_count"] / base["quotes_count"].clip(lower=1)) * 100).round(1)
    base["tier"] = base["risk_score"].apply(lambda s: "LOW_RISK" if s < 15 else ("MEDIUM_RISK" if s < 40 else "HIGH_RISK"))
    return base.sort_values(["risk_score", "supplier"]).reset_index(drop=True)
