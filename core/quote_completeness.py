import pandas as pd

def score_quote_completeness(quotes_df: pd.DataFrame, expected_items: int) -> dict:
    exp = max(1, int(expected_items))
    if quotes_df is None or quotes_df.empty:
        return {"covered_items": 0, "expected_items": exp, "pct": 0.0}
    col = "item_id" if "item_id" in quotes_df.columns else quotes_df.columns[0]
    covered = int(quotes_df[col].astype(str).str.strip().nunique())
    return {"covered_items": covered, "expected_items": exp, "pct": round(min(100.0, (covered / exp) * 100.0), 2)}
