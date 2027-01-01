import pandas as pd
from core.bond_claim_check import evaluate_bond_claim
from core.boq_currency_tag import normalize_currency_code
from core.boq_rate_outlier_pct import compute_outlier_share
from core.db_stats import get_sqlite_summary
from core.export_manifest_v22 import write_v22_manifest
from core.fx_band_check import is_within_fx_band
from core.invoice_po_match import check_po_balance
from core.mobilization_check import check_mobilization_ready
from core.outreach_retry_rule import should_retry_send
from core.proposal_log import build_proposal_entry
from core.rating_decay import apply_rating_decay
from core.scope_creep_guard import detect_scope_creep
from core.signoff_digest import render_signoff_digest
from core.tender_bid_window import validate_bid_window
from core.v22_suite import run_v22_checks
from core.vendor_tier_cap import cap_supplier_allocation

def test_phases_2186_to_2585(tmp_path):
    assert evaluate_bond_claim(15000, 10000, 5)["eligible"] is False
    assert check_mobilization_ready(False, True, True)["missing"] == ["ADVANCE_PAYMENT"]
    assert detect_scope_creep(100, 130)["alert"] is True
    assert apply_rating_decay(80.0, 4, 2.0) == 72.0
    entry = build_proposal_entry("Gulf EPC", "BIDS@KW.COM", 12000, "KWD", "Priyansh")
    assert entry["sender"] == "Priyansh" and entry["email"] == "bids@kw.com"
    assert is_within_fx_band(3.50, 3.15, 3.35) is False
    assert "PENDING" in render_signoff_digest("T-1", False, [])
    assert get_sqlite_summary(str(tmp_path / "none.db"))["exists"] is False
    assert compute_outlier_share(pd.DataFrame([{"iqr_flag": "HIGH"}, {"iqr_flag": "OK"}])) == 50.0
    assert cap_supplier_allocation(90.0, 70.0) == 70.0
    assert validate_bid_window(4, 7) is False
    assert should_retry_send(2, 3, True) is False
    assert check_po_balance(1000, 800, 250)["exceeded"] is True
    assert normalize_currency_code("??", "KWD") == "KWD"
    m = write_v22_manifest(2585, str(tmp_path / "v22.json"))
    assert m.exists()
    assert run_v22_checks()["mob_ready"] is True
