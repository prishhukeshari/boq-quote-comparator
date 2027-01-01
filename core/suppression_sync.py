import pandas as pd

def filter_suppressed_leads(leads_df: pd.DataFrame, suppressed_emails: set[str]) -> tuple[pd.DataFrame, int]:
    if leads_df is None or leads_df.empty:
        return pd.DataFrame(), 0
    blocked = {str(e).strip().lower() for e in (suppressed_emails or set()) if str(e).strip()}
    out = leads_df.copy()
    email_col = "Email" if "Email" in out.columns else out.columns[0]
    mask = out[email_col].astype(str).str.strip().str.lower().isin(blocked)
    return out[~mask].reset_index(drop=True), int(mask.sum())
