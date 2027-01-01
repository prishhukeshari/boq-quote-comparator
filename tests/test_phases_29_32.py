import pandas as pd
from core.campaign_metrics import summarize_outreach_funnel
from core.dedupe_leads import merge_and_dedupe_leads
from core.health_check import run_system_health_check
from core.outreach_guard import is_safe_recipient, select_daily_batch

def test_phases_29_to_32(tmp_path):
    assert is_safe_recipient("procurement@kw.com")
    assert not is_safe_recipient("noreply@kw.com")
    f1 = tmp_path / "a.csv"
    f1.write_text("Email,Company_Name,Outreach_Stage,Last_Sent_Date\ninfo@a.com,A,New,\n", encoding="utf-8")
    merged = merge_and_dedupe_leads([str(f1)], str(tmp_path / "out.csv"))
    assert len(merged) == 1
    batch = select_daily_batch(merged, daily_limit=5)
    assert len(batch) == 1
    funnel = summarize_outreach_funnel(merged)
    assert funnel["new"] == 1
    health = run_system_health_check(".")
    assert "db_ok" in health
