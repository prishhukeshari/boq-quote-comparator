import pandas as pd

def _qty_series(df: pd.DataFrame) -> pd.Series:
    if "qty" in df.columns:
        return pd.to_numeric(df["qty"], errors="coerce")
    return pd.Series([float("nan")] * len(df), index=df.index, dtype="float64")

def check_boq_completeness(boq_df: pd.DataFrame) -> dict:
    if boq_df is None or boq_df.empty:
        return {"rows": 0, "missing_qty": 0, "missing_desc": 0, "complete": False}
    qty = _qty_series(boq_df)
    if "description" in boq_df.columns:
        desc = boq_df["description"].fillna("").astype(str).str.strip()
    else:
        desc = pd.Series([""] * len(boq_df), index=boq_df.index)
    m_qty = int((qty.isna() | (qty <= 0)).sum())
    m_desc = int((desc == "").sum())
    return {"rows": int(len(boq_df)), "missing_qty": m_qty, "missing_desc": m_desc, "complete": (m_qty == 0 and m_desc == 0)}

def audit_boq_completeness(boq_df: pd.DataFrame, quotes_df: pd.DataFrame | None = None) -> dict:
    summary = check_boq_completeness(boq_df)
    field_missing = summary["missing_qty"] + summary["missing_desc"]
    if quotes_df is not None and not quotes_df.empty and boq_df is not None and not boq_df.empty:
        boq_col = "item_code" if "item_code" in boq_df.columns else boq_df.columns[0]
        q_col = "item_id" if "item_id" in quotes_df.columns else quotes_df.columns[0]
        boq_ids = {str(x).strip() for x in boq_df[boq_col] if str(x).strip()}
        q_ids = {str(x).strip() for x in quotes_df[q_col] if str(x).strip()}
        unquoted = sorted(boq_ids - q_ids)
        covered = len(boq_ids & q_ids)
        summary["unquoted_items"] = unquoted
        summary["unquoted_count"] = len(unquoted)
        summary["coverage_pct"] = round((covered / len(boq_ids)) * 100.0, 2) if boq_ids else 0.0
        summary["missing_count"] = len(unquoted) if field_missing == 0 else max(field_missing, len(unquoted))
    else:
        summary["unquoted_items"] = []
        summary["unquoted_count"] = 0
        summary["coverage_pct"] = 0.0 if (boq_df is None or boq_df.empty) else 100.0
        summary["missing_count"] = field_missing
    return summary
