import pandas as pd

def filter_eligible_suppliers(offers_df: pd.DataFrame, blocked: set[str] | None = None) -> tuple[pd.DataFrame, pd.DataFrame]:
    if offers_df is None or offers_df.empty:
        return pd.DataFrame(), pd.DataFrame()
    blocked_norm = {s.strip().lower() for s in (blocked or set())}
    sup_col = "supplier" if "supplier" in offers_df.columns else offers_df.columns[0]
    mask = offers_df[sup_col].astype(str).str.strip().str.lower().isin(blocked_norm)
    return offers_df[~mask].reset_index(drop=True), offers_df[mask].reset_index(drop=True)
