import pandas as pd

def validate_boq_lines(boq_df: pd.DataFrame) -> dict:
    if boq_df is None or boq_df.empty:
        return {"total_lines": 0, "valid_lines": 0, "invalid_lines": 0}
    qty = pd.to_numeric(boq_df.get("qty", 0), errors="coerce").fillna(0.0)
    valid = int((qty > 0).sum())
    total = int(len(boq_df))
    return {"total_lines": total, "valid_lines": valid, "invalid_lines": total - valid}
