import pandas as pd
from core.award_letter import build_award_notice
from core.cashflow_forecast import project_monthly_cashflow
from core.followup_reminder import format_followup_task
from core.subcontractor_scorecard import build_subcontractor_scorecard
from core.unit_drift_log import compute_rate_drift

def run_v17_checks() -> dict:
    cards = build_subcontractor_scorecard(pd.DataFrame([{"supplier": "Gulf Cable", "tech_score": 88, "comm_score": 84, "hse_score": 90}]))
    drift = compute_rate_drift(
        pd.DataFrame([{"item_code": "BOQ-1", "unit_rate": 18.0}]),
        pd.DataFrame([{"item_code": "BOQ-1", "unit_rate": 18.9}]),
    )
    return {
        "award_ready": "TND-1105" in build_award_notice("TND-1105", "Gulf Cable", 25000, "KWD"),
        "scorecard_status": str(cards.loc[0, "status"]),
        "drift_pct": float(drift.loc[0, "drift_pct"]),
        "task": format_followup_task("Kuwait EPC", "bids@kw.com", "Sent_1", 4),
        "cashflow": project_monthly_cashflow([1500, 1500], 45.0),
    }
