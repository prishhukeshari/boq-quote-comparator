import pandas as pd

def split_boq_by_discipline(boq_df: pd.DataFrame) -> dict[str, pd.DataFrame]:
    if boq_df is None or boq_df.empty:
        return {}
    df = boq_df.copy()
    col = "discipline" if "discipline" in df.columns else ("category" if "category" in df.columns else None)
    if not col:
        return {"GENERAL": df.reset_index(drop=True)}
    out = {}
    for k, grp in df.groupby(df[col].fillna("GENERAL").astype(str).str.upper()):
        out[str(k)] = grp.reset_index(drop=True)
    return out
