import pandas as pd
from core.bond_autorenew import should_renew_bond
from core.boq_price_spread import compute_item_spread_pct
from core.deploy_checklist import check_deployment_readiness
from core.esg_trend import compute_esg_delta
from core.fx_hedge_buffer import compute_hedge_buffer
from core.invoice_late_fee import compute_late_fee
from core.meeting_slot_log import format_meeting_confirmation
from core.milestone_signoff import evaluate_milestone_gate
from core.outreach_domain_cap import allow_domain_send
from core.spec_mismatch_check import find_spec_mismatches
from core.tender_addendum_tag import format_addendum_code
from core.vendor_blacklist_guard import is_blacklisted_vendor

def run_v23_checks() -> dict:
    boq = pd.DataFrame([{"item_code": "1", "spec_code": "IEC-60502"}])
    quotes = pd.DataFrame([
        {"item_id": "1", "unit_rate": 100.0, "spec_code": "IEC-60502"},
        {"item_id": "1", "unit_rate": 120.0, "spec_code": "IEC-60502"},
    ])
    return {
        "renew": should_renew_bond(15, True),
        "milestone": evaluate_milestone_gate(5, 5, True)["approved"],
        "mismatches": find_spec_mismatches(boq, quotes),
        "esg": compute_esg_delta(78.0, 82.5),
        "meeting_status": format_meeting_confirmation("EPC", "2027-01-05T09:30:00+04:00")["status"],
        "hedge": compute_hedge_buffer(1000.0, 2.5),
        "deploy": check_deployment_readiness(True, True, True),
        "spread_rows": int(len(compute_item_spread_pct(quotes))),
        "blacklisted": is_blacklisted_vendor("Acme", {"badcorp"}),
        "addendum": format_addendum_code("tnd-2985", 2),
        "domain_ok": allow_domain_send("kw.com", 1, 2),
        "late_fee": compute_late_fee(1000.0, 0),
    }
