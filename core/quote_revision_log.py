import pandas as pd

def compare_revisions(rev_a: pd.DataFrame, rev_b: pd.DataFrame) -> pd.DataFrame:
    if rev_a is None or rev_b is None or rev_a.empty or rev_b.empty:
        return pd.DataFrame(columns=["item_id", "supplier", "rate_a", "rate_b", "change_pct"])
    r_a = "unit_rate" if "unit_rate" in rev_a.columns else "rate"
    r_b = "unit_rate" if "unit_rate" in rev_b.columns else "rate"
    m = rev_a[["item_id", "supplier", r_a]].merge(
        rev_b[["item_id", "supplier", r_b]], on=["item_id", "supplier"], suffixes=("_a", "_b")
    )
    a = pd.to_numeric(m[f"{r_a}_a"], errors="coerce").fillna(0.0)
    b = pd.to_numeric(m[f"{r_b}_b"], errors="coerce").fillna(0.0)
    m["rate_a"] = a
    m["rate_b"] = b
    m["change_pct"] = (((b - a) / a.replace(0, float("nan"))) * 100).round(2)
    return m[["item_id", "supplier", "rate_a", "rate_b", "change_pct"]]
