import pandas as pd

def find_spec_mismatches(boq_df: pd.DataFrame, quotes_df: pd.DataFrame) -> list[str]:
    if boq_df is None or quotes_df is None or boq_df.empty or quotes_df.empty:
        return []
    b_col = "item_code" if "item_code" in boq_df.columns else boq_df.columns[0]
    q_col = "item_id" if "item_id" in quotes_df.columns else quotes_df.columns[0]
    if "spec_code" not in boq_df.columns or "spec_code" not in quotes_df.columns:
        return []
    b_map = dict(zip(boq_df[b_col].astype(str).str.strip(), boq_df["spec_code"].astype(str).str.strip()))
    mismatches = []
    for _, row in quotes_df.iterrows():
        item = str(row[q_col]).strip()
        q_spec = str(row["spec_code"]).strip()
        if item in b_map and b_map[item] and q_spec and b_map[item] != q_spec:
            mismatches.append(item)
    return sorted(set(mismatches))
