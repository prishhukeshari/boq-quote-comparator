import pandas as pd
from core.bond_claim_window import is_claim_window_open
from core.boq_missing_desc import count_missing_descriptions
from core.boq_sum_check import compute_boq_total
from core.boq_unit_price_check import has_positive_rate
from core.crm_reply_classifier import classify_reply_intent
from core.db_optimize_check import check_sqlite_tables_ready
from core.export_manifest_v28 import write_v28_manifest
from core.final_release_manifest import write_final_manifest
from core.fx_forward_points import compute_forward_rate
from core.fx_reval_delta import compute_reval_pnl
from core.invoice_due_alert import is_due_soon
from core.invoice_retention_release import calc_retention_tranche
from core.invoice_tax_summary import summarize_tax_totals
from core.jsrs_cert_check import has_jsrs_active
from core.outreach_bounce_guard import should_quarantine_email
from core.outreach_campaign_tag import build_campaign_tag
from core.outreach_schedule_guard import validate_gulf_send_plan
from core.quote_best_value import pick_lowest_bidder
from core.rate_iqr_guard import flag_iqr_outliers
from core.subcon_backcharge import calc_backcharge_deduction
from core.tender_addendum_check import requires_rebid
from core.tender_bid_bond_pct import required_bond_amount
from core.tender_shortlist_cap import trim_shortlist
from core.v28_suite import run_v28_checks
from core.vendor_icv_tier import classify_icv_tier

def test_phases_5786_to_6785(tmp_path):
    assert is_claim_window_open(20, 14) is False
    assert calc_backcharge_deduction(500, 120)["net_payable"] == 380.0
    q = pd.DataFrame([
        {"item_id": "1", "supplier": "A", "unit_rate": 10.0},
        {"item_id": "1", "supplier": "B", "unit_rate": 10.0},
        {"item_id": "1", "supplier": "C", "unit_rate": 10.0},
        {"item_id": "1", "supplier": "D", "unit_rate": 250.0},
    ])
    assert bool(flag_iqr_outliers(q).loc[3, "iqr_outlier"]) is True
    assert has_jsrs_active(["JSRS"]) is True
    assert classify_reply_intent("unsubscribe") == "OPT_OUT"
    assert compute_forward_rate(3.25, 100) == 3.26
    final_m = write_final_manifest(6785, str(tmp_path / "FINAL_RELEASE_MANIFEST.json"))
    assert final_m.exists()
    assert check_sqlite_tables_ready(str(tmp_path / "missing.db"))["ready"] is False
    assert compute_boq_total(pd.DataFrame([{"qty": 2, "unit_rate": 50.0}])) == 100.0
    assert classify_icv_tier(55.0) == "ICV_LEADER"
    assert required_bond_amount(200000, 5.0) == 10000.0
    assert validate_gulf_send_plan(7, 3, 9)["valid"] is True
    assert calc_retention_tranche(2000, 25.0) == 500.0
    assert count_missing_descriptions(pd.DataFrame([{"description": ""}, {"description": "OK"}])) == 1
    assert pick_lowest_bidder(q, "1") == "A"
    assert compute_reval_pnl(10, 3.0, 3.2) == 2.0
    assert requires_rebid(10.0, 25.0) is False
    assert should_quarantine_email(0, 1) is False
    assert summarize_tax_totals([(200.0, 10.0)])["gross"] == 210.0
    assert has_positive_rate(0.0) is False
    assert trim_shortlist(["A", "B", "C"], 2) == ["A", "B"]
    assert build_campaign_tag("OM", "FAWTARA", 6785) == "OM_FAWTARA_P6785"
    assert is_due_soon(-1, 7) is False
    v28_m = write_v28_manifest(6785, str(tmp_path / "v28.json"))
    assert v28_m.exists()
    assert run_v28_checks()["best"] == "Gulf Cable"
