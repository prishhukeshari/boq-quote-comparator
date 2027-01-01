import pandas as pd

def summarize_variation_orders(vo_df: pd.DataFrame) -> dict:
    if vo_df is None or vo_df.empty:
        return {"vo_count": 0, "approved_amount": 0.0, "pending_amount": 0.0}
    df = vo_df.copy()
    df["amount"] = pd.to_numeric(df.get("amount", 0), errors="coerce").fillna(0.0)
    status = df.get("status", pd.Series("PENDING", index=df.index)).astype(str).str.upper()
    approved = float(df.loc[status == "APPROVED", "amount"].sum())
    pending = float(df.loc[status != "APPROVED", "amount"].sum())
    return {"vo_count": int(len(df)), "approved_amount": round(approved, 3), "pending_amount": round(pending, 3)}
