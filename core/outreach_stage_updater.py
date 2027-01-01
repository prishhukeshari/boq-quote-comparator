import pandas as pd

def advance_lead_stage(df: pd.DataFrame, email: str, next_stage: str, sent_date: str = "") -> pd.DataFrame:
    if df is None or df.empty:
        return pd.DataFrame()
    out = df.copy()
    email_col = "Email" if "Email" in out.columns else out.columns[0]
    target = str(email or "").strip().lower()
    mask = out[email_col].astype(str).str.strip().str.lower() == target
    if "Outreach_Stage" not in out.columns:
        out["Outreach_Stage"] = "New"
    if "Last_Sent_Date" not in out.columns:
        out["Last_Sent_Date"] = ""
    out.loc[mask, "Outreach_Stage"] = str(next_stage).strip()
    if sent_date:
        out.loc[mask, "Last_Sent_Date"] = str(sent_date).strip()
    return out
