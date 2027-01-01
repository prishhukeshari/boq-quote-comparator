import pandas as pd
from core.bond_grace_check import is_within_grace_period
from core.boq_line_check import validate_boq_lines
from core.boq_section_count import count_boq_sections
from core.compliance_score_v25 import compute_compliance_index
from core.crm_deal_stage import map_deal_stage
from core.dlp_tracker import evaluate_dlp_status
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
from core.vendor_insurance_check import check_insurance_coverage

def run_v25_checks() -> dict:
    boq = pd.DataFrame([{"section": "MEP", "qty": 10}, {"section": "CIVIL", "qty": 20}])
    quotes = pd.DataFrame([{"item_id": "1", "supplier": "A", "unit_rate": 100.0}, {"item_id": "1", "supplier": "B", "unit_rate": 110.0}])
    return {
        "grace": is_within_grace_period(4, 10),
        "dlp_closed": evaluate_dlp_status(12, 12, 0)["closed"],
        "med_rows": int(len(flag_median_deviations(quotes))),
        "onboard_ok": check_onboarding_sla(3, 5)["on_track"],
        "stage": map_deal_stage("pilot"),
        "swap": estimate_swap_points(3.25, 3.26, 100),
        "lines": validate_boq_lines(boq),
        "ins_ok": check_insurance_coverage(1000000, 500000, True)["sufficient"],
        "cap_ok": is_within_budget_cap(102, 100, 5.0),
        "sender": resolve_sender_name(None),
        "inv_status": normalize_invoice_status("paid"),
        "sections": count_boq_sections(boq),
        "expired": is_quote_valid(15, 30)["expired"],
        "fx_fresh": check_fx_age(15, 60),
        "lots": len(compute_lot_shares(100, 2)),
        "opt_out": has_optout_token("Please unsubscribe me"),
        "compliance": compute_compliance_index(True, True, True, True),
    }
