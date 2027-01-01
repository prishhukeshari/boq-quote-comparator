import pandas as pd

def validate_tender_inputs(boq_df: pd.DataFrame, quotes_df: pd.DataFrame, offers_df: pd.DataFrame) -> dict:
    errors = []
    if boq_df is None or boq_df.empty:
        errors.append("BOQ is empty")
    if quotes_df is None or quotes_df.empty:
        errors.append("Quotes table is empty")
    if offers_df is None or offers_df.empty:
        errors.append("Offers table is empty")
    return {"valid": len(errors) == 0, "errors": errors}
