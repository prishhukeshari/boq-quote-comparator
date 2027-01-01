import pandas as pd
from core.audit_trail_export import write_audit_events
from core.bond_grace_check import is_within_grace_period
from core.boq_line_check import validate_boq_lines
from core.boq_section_count import count_boq_sections
from core.compliance_score_v25 import compute_compliance_index
from core.crm_deal_stage import map_deal_stage
from core.db_table_list import list_sqlite_tables
from core.dlp_tracker import evaluate_dlp_status
from core.export_manifest_v25 import write_v25_manifest
from core.fx_rate_freshness import check_fx_age
from core.fx_swap_calc import estimate_swap_points
from core.invoice_status_map import normalize_invoice_status
from core.median_rate_guard import flag_median_deviations
from core.onboarding_sla import check_onboarding_sla
from core.outreach_optout_check import has_optout_token
from core.outreach_sender_guard import resolve_sender_name
from core.quote_validity_check import is_quote_valid
from core.tender_bid_cap import is_within_budget_cap
from core.tender_lot_split import compute_lot_shares
from core.v25_suite import run_v25_checks
from core.vendor_insurance_check import check_insurance_coverage

def test_phases_3386_to_4185(tmp_path):
    assert is_within_grace_period(12, 10) is False
    assert evaluate_dlp_status(6, 12, 2)["remaining_months"] == 6
    q = pd.DataFrame([{"item_id": "1", "supplier": "A", "unit_rate": 100.0}, {"item_id": "1", "supplier": "B", "unit_rate": 300.0}])
    assert bool(flag_median_deviations(q, 1.35).loc[1, "flagged"]) is True
    assert check_onboarding_sla(8, 5)["breach_days"] == 3
    assert map_deal_stage("bad") == "NEW"
    assert estimate_swap_points(1.0, 1.05, 10)["total_adjustment"] == 0.5
    ev = write_audit_events([{"phase": 4185}], str(tmp_path / "ev.json"))
    assert ev.exists()
    assert list_sqlite_tables(str(tmp_path / "missing.db")) == []
    boq = pd.DataFrame([{"section": "MEP", "qty": 5}, {"section": "CIVIL", "qty": 0}])
    assert validate_boq_lines(boq)["invalid_lines"] == 1
    assert check_insurance_coverage(100, 500, True)["shortfall"] == 400.0
    assert is_within_budget_cap(120, 100, 5.0) is False
    assert resolve_sender_name("") == "Priyansh"
    assert normalize_invoice_status("late") == "OVERDUE"
    assert count_boq_sections(boq) == 2
    assert is_quote_valid(45, 30)["expired"] is True
    assert check_fx_age(120, 60) is False
    assert compute_lot_shares(100, 4) == [25.0, 25.0, 25.0, 25.0]
    assert has_optout_token("stop emails") is True
    assert compute_compliance_index(True, False, True, True) == 75
    manifest = write_v25_manifest(4185, str(tmp_path / "v25.json"))
    assert manifest.exists()
    assert run_v25_checks()["compliance"] == 100
