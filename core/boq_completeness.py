import pandas as pd

def check_boq_completeness(boq_df: pd.DataFrame) -> dict:
    if boq_df is None or boq_df.empty:
        return {"rows": 0, "missing_qty": 0, "missing_desc": 0, "complete": False}
    qty = pd.to_numeric(boq_df.get("qty", 0), errors="coerce")
    desc = boq_df.get("description", pd.Series("", index=boq_df.index)).fillna("").astype(str).str.strip()
    m_qty = int((qty.isna() | (qty <= 0)).sum())
    m_desc = int((desc == "").sum())
    return {"rows": int(len(boq_df)), "missing_qty": m_qty, "missing_desc": m_desc, "complete": (m_qty == 0 and m_desc == 0)}

def audit_boq_completeness(boq_df: pd.DataFrame, quotes_df: pd.DataFrame | None = None) -> dict:
    summary = check_boq_completeness(boq_df)
    summary["missing_count"] = summary["missing_qty"] + summary["missing_desc"]
    if quotes_df is not None and not quotes_df.empty and boq_df is not None and not boq_df.empty:
        boq_ids = set(boq_df.get("item_code", pd.Series(dtype=str)).astype(str).str.strip())
        q_ids = set(quotes_df.get("item_id", pd.Series(dtype=str)).astype(str).str.strip())
        unquoted = sorted(x for x in (boq_ids - q_ids) if x)
        summary["unquoted_items"] = unquoted
        summary["unquoted_count"] = len(unquoted)
    else:
        summary["unquoted_items"] = []
        summary["unquoted_count"] = 0
    return summary
