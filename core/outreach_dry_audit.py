import pandas as pd
from core.campaign_metrics import summarize_outreach_funnel
from core.email_deliverability import score_lead_quality

def build_outreach_readiness_report(df: pd.DataFrame, has_mx: bool = True) -> dict:
    funnel = summarize_outreach_funnel(df)
    if df is None or df.empty:
        return {"funnel": funnel, "tiers": {}}
    email_col = "Email" if "Email" in df.columns else df.columns[0]
    role_col = "Role_Hint" if "Role_Hint" in df.columns else None
    tiers = {"A_TIER": 0, "B_TIER": 0, "C_TIER": 0, "INVALID": 0}
    for _, r in df.iterrows():
        tier = score_lead_quality(r.get(email_col, ""), has_mx=has_mx, role_hint=str(r.get(role_col, "") if role_col else ""))["tier"]
        tiers[tier] = tiers.get(tier, 0) + 1
    return {"funnel": funnel, "tiers": tiers}
