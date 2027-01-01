import pandas as pd
from core.campaign_metrics import summarize_outreach_funnel
from core.csv_schema_guard import ensure_lead_schema

def build_outreach_card(csv_path: str | Path = "kuwait_buyers.csv") -> dict:
    from pathlib import Path
    p = Path(csv_path)
    if not p.exists() or p.stat().st_size == 0:
        return {"file_exists": False, "funnel": summarize_outreach_funnel(pd.DataFrame())}
    df = ensure_lead_schema(pd.read_csv(p))
    return {"file_exists": True, "funnel": summarize_outreach_funnel(df)}
