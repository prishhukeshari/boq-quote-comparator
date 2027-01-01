import pandas as pd

def score_local_content(offers_df: pd.DataFrame, local_col: str = "local_pct", min_icv: float = 20.0) -> pd.DataFrame:
    if offers_df is None or offers_df.empty:
        return pd.DataFrame(columns=["supplier", "local_pct", "icv_compliant"])
    out = offers_df.copy()
    pct = pd.to_numeric(out.get(local_col, 0), errors="coerce").fillna(0.0)
    out["local_pct"] = pct
    out["icv_compliant"] = pct >= float(min_icv)
    return out[["supplier", "local_pct", "icv_compliant"]]
