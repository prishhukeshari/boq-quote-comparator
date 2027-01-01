import pandas as pd
from core.bond_penalty_cap import cap_bond_penalty
from core.boq_dup_count import count_duplicate_lines
from core.boq_rate_completeness import rate_fill_ratio
from core.crm_priority_map import assign_followup_priority
from core.db_wal_check import get_journal_mode
from core.export_manifest_v26 import write_v26_manifest
from core.fx_collar_check import evaluate_fx_collar
from core.fx_spread_bps import compute_spread_bps
from core.invoice_aging_bucket_v26 import classify_aging_days
from core.iso_cert_check import check_iso_9001
from core.outreach_cadence_v26 import build_cadence_schedule
from core.outreach_reply_rate import compute_reply_rate_pct
from core.progress_holdback import compute_holdback
from core.quote_rank_summary import top_supplier_per_item
from core.rate_zscore_audit import flag_zscore_outliers
from core.signoff_bundle import write_signoff_bundle
from core.tender_award_check import can_issue_award
from core.tender_bid_currency_mix import summarize_bid_currencies
from core.v26_suite import run_v26_checks
from core.vendor_blacklist_count import count_blocked_suppliers

def test_phases_4186_to_4985(tmp_path):
    assert cap_bond_penalty(9000, 4000) == 4000.0
    hb = compute_holdback(2000, 10.0)
    assert hb["net_payable"] == 1800.0
    q = pd.DataFrame([
        {"item_id": "1", "supplier": "A", "unit_rate": 10.0, "currency": "KWD"},
        {"item_id": "1", "supplier": "B", "unit_rate": 10.0, "currency": "KWD"},
        {"item_id": "1", "supplier": "C", "unit_rate": 95.0, "currency": "KWD"},
    ])
    assert bool(flag_zscore_outliers(q, 1.0).loc[2, "outlier"]) is True
    assert check_iso_9001(["ISO9001"]) is True
    assert assign_followup_priority(5000, 25000) == "NORMAL"
    assert evaluate_fx_collar(3.50, 3.15, 3.35)["clamped"] == 3.35
    b = write_signoff_bundle("T-4985", ["Priyansh"], str(tmp_path / "sign.json"))
    assert b.exists()
    assert get_journal_mode(str(tmp_path / "no.db")) == "MISSING"
    assert rate_fill_ratio(q) == 100.0
    assert count_blocked_suppliers(["X", "Y"], ["x"]) == 1
    assert summarize_bid_currencies(q) == {"KWD": 3}
    assert build_cadence_schedule(21, 7)["estimated_days"] == 3
    assert classify_aging_days(120) == "90_PLUS_DAYS"
    assert count_duplicate_lines(pd.DataFrame([{"item_code": "A"}, {"item_code": "A"}])) == 1
    top = top_supplier_per_item(q)
    assert top.loc[0, "supplier"] == "A"
    assert compute_spread_bps(1.0, 1.005) == 50.0
    assert can_issue_award(0, True, True) is False
    assert compute_reply_rate_pct(10, 100) == 10.0
    m = write_v26_manifest(4985, str(tmp_path / "v26.json"))
    assert m.exists()
    assert run_v26_checks()["award_ok"] is True
