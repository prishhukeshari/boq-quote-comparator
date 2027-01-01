import pandas as pd
from core.boq_matcher import normalize_unit

def audit_units(df: pd.DataFrame, unit_col: str = "unit") -> pd.DataFrame:
    if df is None or df.empty or unit_col not in df.columns:
        return pd.DataFrame(columns=["raw_unit", "normalized_unit", "changed"])
    raw = df[unit_col].fillna("").astype(str)
    norm = raw.apply(normalize_unit)
    return pd.DataFrame({"raw_unit": raw, "normalized_unit": norm, "changed": raw.str.upper().str.strip() != norm}).drop_duplicates()
