import pandas as pd

def summarize_pricing_mix(boq_df: pd.DataFrame) -> dict:
    if boq_df is None or boq_df.empty:
        return {"lump_sum_count": 0, "unit_rate_count": 0, "lump_sum_pct": 0.0}
    uom = boq_df.get("uom", pd.Series("", index=boq_df.index)).astype(str).str.upper().str.strip()
    ls = int(uom.isin({"LS", "LUMP", "LOT"}).sum())
    total = int(len(boq_df))
    ur = total - ls
    return {"lump_sum_count": ls, "unit_rate_count": ur, "lump_sum_pct": round((ls / total) * 100.0, 2) if total else 0.0}
