import pandas as pd
from core.addendum_diff import diff_boq_versions
from core.boq_rounding_check import find_rounding_discrepancies
from core.outreach_daily_ledger import append_send_event
from core.quote_currency_variance import compute_currency_impact
from core.reply_stage_router import route_reply_to_stage
from core.supplier_quote_lateness import flag_late_submissions
from core.tender_qa_tracker import summarize_qa_log
from core.v14_suite import run_v14_checks
from core.warranty_compliance import check_warranty_sla

def test_phases_616_to_705(tmp_path):
    fx = compute_currency_impact(pd.DataFrame([{"supplier": "A", "base_price": 10, "fx_rate": 3.25}]))
    assert float(fx.loc[0, "converted"]) == 32.5
    assert check_warranty_sla(12, 24)["compliant"] is False
    diff = diff_boq_versions(pd.DataFrame([{"item_code": "1", "qty": 10}]), pd.DataFrame([{"item_code": "1", "qty": 15}]))
    assert float(diff.loc[0, "qty_delta"]) == 5.0
    assert route_reply_to_stage("Please unsubscribe") == "Suppressed"
    assert summarize_qa_log(pd.DataFrame([{"status": "OPEN"}, {"status": "ANSWERED"}]))["answered_pct"] == 50.0
    assert flag_late_submissions(18, 14)["is_late"] is True
    bad = find_rounding_discrepancies(pd.DataFrame([{"qty": 2, "unit_rate": 10.0, "line_total": 25.0}]))
    assert len(bad) == 1
    ledger = append_send_event("bids@kw.com", "Sent_1", "Priyansh", str(tmp_path / "ledger.json"))
    assert ledger.exists()
    assert run_v14_checks()["warranty"]["compliant"] is True
