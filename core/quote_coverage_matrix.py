import pandas as pd

def build_coverage_summary(boq_df: pd.DataFrame, quotes_df: pd.DataFrame) -> pd.DataFrame:
    if boq_df is None or boq_df.empty:
        return pd.DataFrame(columns=["item_code", "quotes_received", "covered"])
    b_col = "item_code" if "item_code" in boq_df.columns else boq_df.columns[0]
    q_col = "item_id" if quotes_df is not None and not quotes_df.empty and "item_id" in quotes_df.columns else None
    counts = {}
    if quotes_df is not None and not quotes_df.empty and q_col:
        counts = quotes_df[q_col].astype(str).str.strip().value_counts().to_dict()
    rows = []
    for code in boq_df[b_col].astype(str).str.strip():
        c = int(counts.get(code, 0))
        rows.append({"item_code": code, "quotes_received": c, "covered": c > 0})
    return pd.DataFrame(rows)
