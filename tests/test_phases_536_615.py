import pandas as pd
from core.audit_hash_chain import compute_record_hash
from core.bond_expiry_guard import check_bond_validity
from core.bounce_rate_guard import evaluate_bounce_rate
from core.boq_missing_specs import find_missing_spec_rows
from core.cadence_checker import validate_send_interval
from core.executive_digest_pack import render_portfolio_digest
from core.export_cleanup import list_stale_exports
from core.fx_lock_check import check_fx_lock
from core.invoice_line_audit import audit_invoice_lines
from core.item_rate_variance import compute_item_spreads
from core.lead_role_filter import filter_buyer_leads
from core.retention_release_log import build_release_milestones
from core.rfq_sla_summary import summarize_rfq_sla
from core.subcontractor_kyc import validate_subcontractor_doc
from core.supplier_tier_matrix import assign_supplier_tiers
from core.tender_priority import rank_tender_priority
from core.v13_suite import run_v13_checks
from core.webhook_payload import build_erp_webhook

def test_phases_536_to_615(tmp_path):
    assert check_bond_validity(10)["status"] == "RENEW_SOON"
    assert validate_subcontractor_doc(True, False, True)["missing"] == ["TAX_CERT"]
    spreads = compute_item_spreads(pd.DataFrame([{"item_id": "1", "unit_rate": 10}, {"item_id": "1", "unit_rate": 15}]))
    assert float(spreads.loc[0, "spread_abs"]) == 5.0
    assert evaluate_bounce_rate(100, 10)["pause_campaign"] is True
    assert validate_send_interval(180)["interval_ok"] is True
    assert bool(audit_invoice_lines(pd.DataFrame([{"line_id": "1", "expected": 100, "billed": 110}])).loc[0, "mismatch"]) is True
    assert build_erp_webhook("AWARD", "T-1", {"ok": True})["tender_id"] == "T-1"
    assert "KWD" in render_portfolio_digest(1, 100, 10, "KWD")
    assert assign_supplier_tiers(pd.DataFrame([{"supplier": "A", "score": 70}])).loc[0, "tier"] == "TIER_2"
    assert len(find_missing_spec_rows(pd.DataFrame([{"description": "x"}]))) == 1
    assert check_fx_lock(3.25, 3.50)["breach"] is True
    assert len(build_release_milestones(5000)) == 2
    assert len(filter_buyer_leads(pd.DataFrame([{"Role_Hint": "Estimator"}]))) == 1
    assert rank_tender_priority(500000, 3) == "P0_CRITICAL"
    assert summarize_rfq_sla(20, 18)["sla_pct"] == 90.0
    assert len(compute_record_hash("0", "abc")) == 24
    assert list_stale_exports(str(tmp_path / "missing")) == []
    assert run_v13_checks()["kyc"]["approved"] is True
