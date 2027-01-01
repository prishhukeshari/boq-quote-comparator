import pandas as pd

def bucket_invoice_aging(df: pd.DataFrame) -> pd.DataFrame:
    if df is None or df.empty:
        return pd.DataFrame(columns=["invoice_id", "days_overdue", "bucket"])
    out = df.copy()
    d = pd.to_numeric(out.get("days_overdue", 0), errors="coerce").fillna(0).astype(int)
    out["days_overdue"] = d
    out["bucket"] = d.apply(lambda x: "CURRENT" if x <= 0 else ("1-30d" if x <= 30 else ("31-60d" if x <= 60 else "60d+")))
    return out
