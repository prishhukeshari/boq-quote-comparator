import pandas as pd
from core.bond_release_log import build_bond_release_schedule
from core.boq_price_dispersion import compute_cv_by_item
from core.boq_zero_qty import count_zero_qty_items
from core.crm_sync_payload import build_crm_stage_event
from core.export_bundle_tag import build_export_filename
from core.fx_forward_lock import evaluate_forward_hedge
from core.hse_audit_check import evaluate_hse_readiness
from core.invoice_currency_check import is_supported_currency
from core.outreach_reply_sla import is_reply_overdue
from core.pricing_mix import summarize_pricing_mix
from core.rebate_tiers import calculate_volume_rebate
from core.signoff_gate import check_approval_matrix
from core.tender_bid_spread import compute_bid_spread_ratio
from core.vendor_doc_expiry import summarize_doc_expiry

def run_v20_checks() -> dict:
    boq = pd.DataFrame([{"item_code": "1", "uom": "LS", "qty": 1}, {"item_code": "2", "uom": "M", "qty": 50}])
    quotes = pd.DataFrame([{"item_id": "1", "unit_rate": 10.0}, {"item_id": "1", "unit_rate": 12.0}])
    return {
        "bond_tranches": len(build_bond_release_schedule(10000, 2)),
        "hse_ok": evaluate_hse_readiness(0.2, True, True)["passed"],
        "mix": summarize_pricing_mix(boq),
        "rebate": calculate_volume_rebate(60000),
        "crm_stage": build_crm_stage_event("a@kw.com", "EPC", "Replied_Hot")["stage"],
        "fx_hedge": evaluate_forward_hedge(3.25, 3.24, 10000),
        "signoff_ok": check_approval_matrix(30000, True, False, False)["approved"],
        "cv_rows": int(len(compute_cv_by_item(quotes))),
        "docs": summarize_doc_expiry([45, 10, -2]),
        "spread": compute_bid_spread_ratio(100, 125),
        "overdue": is_reply_overdue(30, 24),
        "ccy_ok": is_supported_currency("KWD"),
        "zero_qty": count_zero_qty_items(boq),
        "fname": build_export_filename("TND-1835", "zip"),
    }
