import pandas as pd
from core.bond_penalty_cap import cap_bond_penalty
from core.boq_dup_count import count_duplicate_lines
from core.boq_rate_completeness import rate_fill_ratio
from core.crm_priority_map import assign_followup_priority
from core.fx_collar_check import evaluate_fx_collar
from core.fx_spread_bps import compute_spread_bps
from core.invoice_aging_bucket_v26 import classify_aging_days
from core.iso_cert_check import check_iso_9001
from core.outreach_cadence_v26 import build_cadence_schedule
from core.outreach_reply_rate import compute_reply_rate_pct
from core.progress_holdback import compute_holdback
from core.quote_rank_summary import top_supplier_per_item
from core.rate_zscore_audit import flag_zscore_outliers
from core.tender_award_check import can_issue_award
from core.tender_bid_currency_mix import summarize_bid_currencies
from core.vendor_blacklist_count import count_blocked_suppliers

def run_v26_checks() -> dict:
    boq = pd.DataFrame([{"item_code": "1"}, {"item_code": "1"}])
    quotes = pd.DataFrame([
        {"item_id": "1", "supplier": "Gulf Cable", "unit_rate": 18.0, "currency": "KWD"},
        {"item_id": "1", "supplier": "Al-Noor", "unit_rate": 21.0, "currency": "KWD"},
    ])
    return {
        "penalty": cap_bond_penalty(8000, 5000),
        "holdback": compute_holdback(1000, 10.0),
        "zscore_rows": int(len(flag_zscore_outliers(quotes))),
        "iso_ok": check_iso_9001(["ISO-9001"]),
        "priority": assign_followup_priority(30000),
        "collar": evaluate_fx_collar(3.25, 3.15, 3.35)["within_collar"],
        "fill_pct": rate_fill_ratio(quotes),
        "blocked": count_blocked_suppliers(["Gulf Cable"], {"bad"}),
        "ccy_mix": summarize_bid_currencies(quotes),
        "cadence": build_cadence_schedule(14, 7)["estimated_days"],
        "aging": classify_aging_days(45),
        "dups": count_duplicate_lines(boq),
        "top_rows": int(len(top_supplier_per_item(quotes))),
        "bps": compute_spread_bps(3.25, 3.26),
        "award_ok": can_issue_award(2, True, True),
        "reply_pct": compute_reply_rate_pct(6, 60),
    }
