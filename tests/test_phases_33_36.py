import pandas as pd
from core.email_deliverability import score_lead_quality
from core.follow_up_scheduler import build_follow_up_queue
from core.json_snapshot import save_run_snapshot
from core.retainer_calculator import estimate_retainer_roi

def test_phases_33_to_36(tmp_path):
    q = score_lead_quality("procurement@galfar.com", has_mx=True, role_hint="Procurement")
    assert q["tier"] == "A_TIER"
    df = pd.DataFrame([{"Email": "a@kw.com", "Company_Name": "A", "Outreach_Stage": "New", "Last_Sent_Date": ""}])
    queue = build_follow_up_queue(df)
    assert len(queue) == 1 and queue.loc[0, "Next_Stage"] == "Sent_1"
    roi = estimate_retainer_roi(6, 250000, 12)
    assert roi["roi_multiple"] > 1.0
    snap = save_run_snapshot({"currency": "KWD", "kpis": {"total_quoted": 100.0}, "split": {}}, str(tmp_path / "snap.json"))
    assert snap.exists()
