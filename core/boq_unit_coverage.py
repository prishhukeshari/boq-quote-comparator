import pandas as pd

def summarize_uom_coverage(boq_df: pd.DataFrame) -> dict:
    if boq_df is None or boq_df.empty or "uom" not in boq_df.columns:
        return {"rows": 0, "unique_uoms": 0, "missing_uom": 0}
    s = boq_df["uom"].fillna("").astype(str).str.strip()
    return {
        "rows": int(len(boq_df)),
        "unique_uoms": int(s[s != ""].nunique()),
        "missing_uom": int((s == "").sum()),
    }
