import pandas as pd

def suppress_bounced_leads(leads_df: pd.DataFrame, bounced_emails: set[str]) -> tuple[pd.DataFrame, int]:
    if leads_df is None or leads_df.empty:
        return pd.DataFrame(), 0
    bounced_norm = {e.strip().lower() for e in bounced_emails}
    out = leads_df.copy()
    email_col = "Email" if "Email" in out.columns else out.columns[0]
    mask = out[email_col].astype(str).str.strip().str.lower().isin(bounced_norm)
    out.loc[mask, "Outreach_Stage"] = "Bounced"
    return out, int(mask.sum())
