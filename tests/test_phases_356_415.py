import pandas as pd
from core.addendum_tracker import summarize_addendums
from core.bank_guarantee import compute_bg_schedule
from core.crm_reply_tagger import tag_replies_dataframe
from core.pilot_readiness import score_pilot_readiness
from core.quote_revision_log import compare_revisions
from core.v10_suite import run_v10_checks

def test_phases_356_to_415():
    assert summarize_addendums(pd.DataFrame([{"qty_delta": 5, "cost_delta": 50}]))["count"] == 1
    assert compute_bg_schedule(10000, 10, 10)["total_bg"] == 2000.0
    rev = compare_revisions(
        pd.DataFrame([{"item_id": "1", "supplier": "A", "unit_rate": 100.0}]),
        pd.DataFrame([{"item_id": "1", "supplier": "A", "unit_rate": 90.0}]),
    )
    assert float(rev.loc[0, "change_pct"]) == -10.0
    tagged = tag_replies_dataframe(pd.DataFrame([{"reply_text": "Please unsubscribe"}]))
    assert tagged.loc[0, "crm_tag"] == "OPT_OUT"
    assert score_pilot_readiness(50, 16, True, True)["status"] == "PRODUCTION_READY"
    assert "readiness" in run_v10_checks()
