import pandas as pd
from core.bond_claim_window import is_claim_window_open
from core.boq_missing_desc import count_missing_descriptions
from core.boq_sum_check import compute_boq_total
from core.boq_unit_price_check import has_positive_rate
from core.crm_reply_classifier import classify_reply_intent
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
from core.vendor_icv_tier import classify_icv_tier

def run_v28_checks() -> dict:
    boq = pd.DataFrame([{"qty": 10, "unit_rate": 25.0, "description": "Cable"}])
    quotes = pd.DataFrame([
        {"item_id": "1", "supplier": "Gulf Cable", "unit_rate": 18.0},
        {"item_id": "1", "supplier": "Al-Noor", "unit_rate": 22.0},
    ])
    return {
        "claim_open": is_claim_window_open(5, 14),
        "backcharge": calc_backcharge_deduction(1000, 100)["net_payable"],
        "iqr_rows": int(len(flag_iqr_outliers(quotes))),
        "jsrs": has_jsrs_active(["JSRS", "ISO9001"]),
        "intent": classify_reply_intent("Please share BOQ pricing"),
        "fwd": compute_forward_rate(3.25, 50),
        "boq_total": compute_boq_total(boq),
        "icv_tier": classify_icv_tier(40.0),
        "bond": required_bond_amount(100000, 5.0),
        "plan_ok": validate_gulf_send_plan(7, 3, 9)["valid"],
        "tranche": calc_retention_tranche(1000, 50.0),
        "missing_desc": count_missing_descriptions(boq),
        "best": pick_lowest_bidder(quotes, "1"),
        "pnl": compute_reval_pnl(100, 3.25, 3.26),
        "rebid": requires_rebid(30.0),
        "quarantine": should_quarantine_email(1, 1),
        "tax": summarize_tax_totals([(100.0, 5.0)]),
        "rate_ok": has_positive_rate(12.5),
        "shortlist_len": len(trim_shortlist(["A", "B", "C", "D", "E"], 4)),
        "tag": build_campaign_tag("KW", "BOQ", 6785),
        "due_soon": is_due_soon(3, 7),
    }
