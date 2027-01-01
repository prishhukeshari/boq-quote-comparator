import pandas as pd

REQUIRED_LEAD_COLS = ("Email", "Company_Name", "Outreach_Stage", "Last_Sent_Date")

def ensure_lead_schema(df: pd.DataFrame) -> pd.DataFrame:
    out = df.copy() if df is not None else pd.DataFrame()
    for col in REQUIRED_LEAD_COLS:
        if col not in out.columns:
            out[col] = "New" if col == "Outreach_Stage" else ""
    out["Email"] = out["Email"].astype(str).str.strip().str.lower()
    out["Company_Name"] = out["Company_Name"].fillna("").astype(str).str.strip()
    out["Outreach_Stage"] = out["Outreach_Stage"].fillna("New").replace("", "New").astype(str).str.strip()
    out["Last_Sent_Date"] = out["Last_Sent_Date"].fillna("").astype(str).str.strip()
    return out
