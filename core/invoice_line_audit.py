import pandas as pd

def audit_invoice_lines(df: pd.DataFrame, tol: float = 0.05) -> pd.DataFrame:
    if df is None or df.empty:
        return pd.DataFrame(columns=["line_id", "expected", "billed", "mismatch"])
    out = df.copy()
    exp = pd.to_numeric(out.get("expected", 0), errors="coerce").fillna(0.0)
    bil = pd.to_numeric(out.get("billed", 0), errors="coerce").fillna(0.0)
    out["mismatch"] = (bil - exp).abs() > float(tol)
    return out
