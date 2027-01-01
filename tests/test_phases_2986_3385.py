import pandas as pd
from core.audit_hash import compute_payload_hash
from core.bond_currency_match import check_bond_currency
from core.boq_rate_spread_abs import compute_item_spread_abs
from core.crm_task_tag import build_crm_followup_tag
from core.db_backup_check import check_backup_freshness
from core.esg_cert_check import has_required_esg_certs
from core.export_manifest_v24 import write_v24_manifest
from core.fx_slippage_alert import detect_fx_slippage
from core.invoice_duplicate_key import make_invoice_key
from core.outreach_throttle_v24 import calc_daily_batch
from core.rounding_tolerance import within_rounding_tol
from core.tender_deadline_guard import is_tender_open
from core.v24_suite import run_v24_checks
from core.vendor_tier_rank import rank_vendor_tier
from core.warranty_tracker import evaluate_warranty_months

def test_phases_2986_to_3385(tmp_path):
    assert check_bond_currency("OMR", "OMR") is True
    assert evaluate_warranty_months(6, 12)["compliant"] is False
    assert within_rounding_tol(100.0, 102.0, 0.5) is False
    esg = has_required_esg_certs(["ISO14001"])
    assert esg["compliant"] is False and "ISO45001" in esg["missing"]
    tag = build_crm_followup_tag("Gulf EPC", "HIGH", "Priyansh")
    assert tag["owner"] == "Priyansh" and tag["tag"] == "BOQ_HIGH"
    assert detect_fx_slippage(100.0, 105.0, 1.5)["alert"] is True
    assert len(compute_payload_hash("abc")) == 16
    assert check_backup_freshness(str(tmp_path / "no.bak"))["exists"] is False
    sp = compute_item_spread_abs(pd.DataFrame([{"item_id": "1", "unit_rate": 10.0}, {"item_id": "1", "unit_rate": 14.5}]))
    assert float(sp.loc[0, "spread_abs"]) == 4.5
    assert rank_vendor_tier(80.0) == "TIER_2"
    assert is_tender_open(-1) is False
    assert calc_daily_batch(20, 7, 3)["duration_min"] == 18
    assert make_invoice_key("a", "1") == "A::1"
    manifest = write_v24_manifest(3385, str(tmp_path / "v24.json"))
    assert manifest.exists()
    assert run_v24_checks()["bond_ccy"] is True
