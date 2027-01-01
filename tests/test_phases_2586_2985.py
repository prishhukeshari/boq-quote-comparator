import pandas as pd
from core.bond_autorenew import should_renew_bond
from core.boq_price_spread import compute_item_spread_pct
from core.db_row_audit import sum_sqlite_rows
from core.deploy_checklist import check_deployment_readiness
from core.esg_trend import compute_esg_delta
from core.export_manifest_v23 import write_v23_manifest
from core.fx_hedge_buffer import compute_hedge_buffer
from core.invoice_late_fee import compute_late_fee
from core.meeting_slot_log import format_meeting_confirmation
from core.milestone_signoff import evaluate_milestone_gate
from core.outreach_domain_cap import allow_domain_send
from core.spec_mismatch_check import find_spec_mismatches
from core.tender_addendum_tag import format_addendum_code
from core.v23_suite import run_v23_checks
from core.vendor_blacklist_guard import is_blacklisted_vendor

def test_phases_2586_to_2985(tmp_path):
    assert should_renew_bond(10, True, 30) is True
    assert evaluate_milestone_gate(3, 5, True)["completion_pct"] == 60.0
    boq = pd.DataFrame([{"item_code": "1", "spec_code": "SPEC-A"}])
    quotes = pd.DataFrame([{"item_id": "1", "spec_code": "SPEC-B", "unit_rate": 50.0}])
    assert find_spec_mismatches(boq, quotes) == ["1"]
    assert compute_esg_delta(70.0, 75.0)["improved"] is True
    m = format_meeting_confirmation("Gulf EPC", "2027-01-05T09:30:00+04:00", sender="Priyansh")
    assert m["sender"] == "Priyansh" and m["status"] == "CONFIRMED"
    assert compute_hedge_buffer(1000.0, 5.0)["buffered_total"] == 1050.0
    assert check_deployment_readiness(True, False, True)["deployable"] is False
    assert sum_sqlite_rows(str(tmp_path / "missing.db")) == 0
    sp = compute_item_spread_pct(pd.DataFrame([{"item_id": "1", "unit_rate": 100.0}, {"item_id": "1", "unit_rate": 150.0}]))
    assert float(sp.loc[0, "spread_pct"]) == 50.0
    assert is_blacklisted_vendor("BadCorp", ["badcorp"]) is True
    assert format_addendum_code("t-1", 3) == "T-1-REV03"
    assert allow_domain_send("kw.com", 2, 2) is False
    assert compute_late_fee(1000.0, 30, 1.5) == 15.0
    manifest = write_v23_manifest(2985, str(tmp_path / "v23.json"))
    assert manifest.exists()
    assert run_v23_checks()["deploy"]["deployable"] is True
