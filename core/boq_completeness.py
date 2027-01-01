import pandas as pd

def check_boq_completeness(boq_df: pd.DataFrame) -> dict:
    if boq_df is None or boq_df.empty:
        return {"rows": 0, "missing_qty": 0, "missing_desc": 0, "complete": False}
    qty = pd.to_numeric(boq_df.get("qty", 0), errors="coerce")
    desc = boq_df.get("description", pd.Series("", index=boq_df.index)).fillna("").astype(str).str.strip()
    m_qty = int((qty.isna() | (qty <= 0)).sum())
    m_desc = int((desc == "").sum())
    return {"rows": int(len(boq_df)), "missing_qty": m_qty, "missing_desc": m_desc, "complete": (m_qty == 0 and m_desc == 0)}

def audit_boq_completeness(boq_df: pd.DataFrame) -> dict:
    summary = check_boq_completeness(boq_df)
    summary["missing_count"] = summary["missing_qty"] + summary["missing_desc"]
    return summary
