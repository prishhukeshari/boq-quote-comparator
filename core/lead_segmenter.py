import pandas as pd

ROLE_BUCKETS = {
    "Estimation_QS": ("estimation", "qs", "quantity", "estimator", "tenders", "bid"),
    "Procurement": ("procurement", "purchasing", "buyer", "supply", "sourcing"),
    "Commercial_Finance": ("commercial", "contracts", "finance", "accounts", "cfo"),
}

def segment_leads(df: pd.DataFrame) -> pd.DataFrame:
    if df is None or df.empty:
        return pd.DataFrame(columns=["Email", "Segment"])
    out = df.copy()
    email_col = "Email" if "Email" in out.columns else out.columns[0]
    role_col = "Role_Hint" if "Role_Hint" in out.columns else None
    segments = []
    for _, r in out.iterrows():
        hay = f"{r.get(email_col, '')} {r.get(role_col, '') if role_col else ''}".lower()
        bucket = "General_Management"
        for seg, keys in ROLE_BUCKETS.items():
            if any(k in hay for k in keys):
                bucket = seg
                break
        segments.append(bucket)
    out["Segment"] = segments
    return out
