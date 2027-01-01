import pandas as pd
from core.award_letter import build_award_notice
from core.cashflow_forecast import project_monthly_cashflow
from core.followup_reminder import format_followup_task
from core.subcontractor_scorecard import build_subcontractor_scorecard
from core.unit_drift_log import compute_rate_drift
from core.v17_suite import run_v17_checks

def test_phases_956_to_1105():
    letter = build_award_notice("T-1", "Gulf Cable", 1000, "KWD", "Priyansh")
    assert "Priyansh" in letter and "KWD" in letter
    sc = build_subcontractor_scorecard(pd.DataFrame([{"supplier": "A", "tech_score": 90, "comm_score": 90, "hse_score": 90}]))
    assert sc.loc[0, "status"] == "APPROVED"
    dr = compute_rate_drift(pd.DataFrame([{"item_code": "1", "unit_rate": 100}]), pd.DataFrame([{"item_code": "1", "unit_rate": 105}]))
    assert float(dr.loc[0, "drift_pct"]) == 5.0
    task = format_followup_task("EPC", "a@kw.com", "Sent_1", 3)
    assert task["action"] == "SEND_FOLLOWUP_1" and task["due_in_days"] == 3
    cf = project_monthly_cashflow([1000, 2000], 100)
    assert cf["net_cashflow_usd"] == 2900.0
    assert run_v17_checks()["award_ready"] is True
