import pandas as pd

def find_nonstandard_units(boq_df: pd.DataFrame, allowed: tuple[str, ...] = ("EA", "M", "M2", "M3", "KG", "TON", "LS", "SET")) -> list[str]:
    if boq_df is None or boq_df.empty or "uom" not in boq_df.columns:
        return []
    allowed_set = {u.upper() for u in allowed}
    vals = boq_df["uom"].astype(str).str.strip().str.upper()
    return sorted({v for v in vals if v and v not in allowed_set})
