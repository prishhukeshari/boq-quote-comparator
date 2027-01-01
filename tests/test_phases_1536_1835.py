import pandas as pd
from core.bond_release_log import build_bond_release_schedule
from core.boq_price_dispersion import compute_cv_by_item
from core.boq_zero_qty import count_zero_qty_items
from core.crm_sync_payload import build_crm_stage_event
from core.db_integrity import run_sqlite_integrity_check
from core.export_bundle_tag import build_export_filename
from core.fx_forward_lock import evaluate_forward_hedge
from core.hse_audit_check import evaluate_hse_readiness
from core.invoice_currency_check import is_supported_currency
from core.outreach_reply_sla import is_reply_overdue
from core.pricing_mix import summarize_pricing_mix
from core.rebate_tiers import calculate_volume_rebate
from core.signoff_gate import check_approval_matrix
from core.tender_bid_spread import compute_bid_spread_ratio
from core.v20_suite import run_v20_checks
from core.vendor_doc_expiry import summarize_doc_expiry

def test_phases_1536_to_1835(tmp_path):
    sched = build_bond_release_schedule(1000, 2)
    assert len(sched) == 2 and sched[0]["amount"] == 500.0
    assert evaluate_hse_readiness(1.2, False, True)["passed"] is False
    mix = summarize_pricing_mix(pd.DataFrame([{"uom": "LS"}, {"uom": "EA"}]))
    assert mix["lump_sum_pct"] == 50.0
    assert calculate_volume_rebate(120000)["rebate_pct"] == 5.0
    assert build_crm_stage_event("A@KW.COM", "EPC", "New", "Priyansh")["owner"] == "Priyansh"
    assert evaluate_forward_hedge(3.25, 3.20, 1000)["favorable"] is True
    assert check_approval_matrix(300000, True, True, False)["approved"] is False
    assert run_sqlite_integrity_check(str(tmp_path / "missing.db"))["exists"] is False
    cv = compute_cv_by_item(pd.DataFrame([{"item_id": "1", "unit_rate": 10.0}, {"item_id": "1", "unit_rate": 10.0}]))
    assert float(cv.loc[0, "cv_pct"]) == 0.0
    assert summarize_doc_expiry([10, -1]) == {"total": 2, "expired": 1, "expiring_soon": 1}
    assert compute_bid_spread_ratio(100, 150) == 0.5
    assert is_reply_overdue(5, 24) is False
    assert is_supported_currency("OMR") is True
    assert count_zero_qty_items(pd.DataFrame([{"qty": 0}, {"qty": 5}])) == 1
    assert build_export_filename("T-1", "xlsx", "p1835").endswith(".xlsx")
    assert run_v20_checks()["hse_ok"] is True
