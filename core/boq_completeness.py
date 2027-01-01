import pandas as pd

def audit_boq_completeness(boq_df: pd.DataFrame, quotes_df: pd.DataFrame) -> dict:
    if boq_df is None or boq_df.empty:
        return {"boq_items": 0, "quoted_items": 0, "missing_count": 0, "coverage_pct": 0.0}
    boq_codes = set(boq_df.get("item_code", pd.Series(dtype=str)).astype(str).str.strip())
    boq_codes.discard("")
    if not boq_codes:
        boq_codes = set(range(len(boq_df)))
    q_ids = set()
    if quotes_df is not None and not quotes_df.empty:
        col = "boq_ref" if "boq_ref" in quotes_df.columns else ("item_id" if "item_id" in quotes_df.columns else None)
        if col:
            q_ids = set(quotes_df[col].astype(str).str.strip())
    covered = len(boq_codes & q_ids)
    total = len(boq_codes)
    missing = max(0, total - covered)
    coverage = round((covered / total) * 100, 1) if total else 0.0
    return {"boq_items": total, "quoted_items": covered, "missing_count": missing, "coverage_pct": coverage}
