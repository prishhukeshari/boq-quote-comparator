import pandas as pd

def summarize_addendums(add_df: pd.DataFrame) -> dict:
    if add_df is None or add_df.empty:
        return {"count": 0, "net_qty_delta": 0.0, "net_cost_delta": 0.0}
    df = add_df.copy()
    qty_d = pd.to_numeric(df.get("qty_delta", 0), errors="coerce").fillna(0.0)
    cost_d = pd.to_numeric(df.get("cost_delta", 0), errors="coerce").fillna(0.0)
    return {
        "count": int(len(df)),
        "net_qty_delta": round(float(qty_d.sum()), 3),
        "net_cost_delta": round(float(cost_d.sum()), 3),
    }
