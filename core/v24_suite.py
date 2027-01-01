import pandas as pd
from core.audit_hash import compute_payload_hash
from core.bond_currency_match import check_bond_currency
from core.boq_rate_spread_abs import compute_item_spread_abs
from core.crm_task_tag import build_crm_followup_tag
from core.esg_cert_check import has_required_esg_certs
from core.fx_slippage_alert import detect_fx_slippage
from core.invoice_duplicate_key import make_invoice_key
from core.outreach_throttle_v24 import calc_daily_batch
from core.rounding_tolerance import within_rounding_tol
from core.tender_deadline_guard import is_tender_open
from core.vendor_tier_rank import rank_vendor_tier
from core.warranty_tracker import evaluate_warranty_months

def run_v24_checks() -> dict:
    quotes = pd.DataFrame([
        {"item_id": "1", "unit_rate": 100.0},
        {"item_id": "1", "unit_rate": 115.0},
    ])
    return {
        "bond_ccy": check_bond_currency("KWD", "kwd"),
        "warranty": evaluate_warranty_months(24, 12)["compliant"],
        "tol_ok": within_rounding_tol(10.0, 10.02, 0.05),
        "esg": has_required_esg_certs(["ISO14001", "ISO45001"])["compliant"],
        "crm_owner": build_crm_followup_tag("EPC", "HIGH")["owner"],
        "fx_alert": detect_fx_slippage(3.25, 3.26)["alert"],
        "hash_len": len(compute_payload_hash("T-3385")),
        "spread_rows": int(len(compute_item_spread_abs(quotes))),
        "tier": rank_vendor_tier(92.0),
        "open": is_tender_open(5),
        "batch": calc_daily_batch(10, 7, 3)["count"],
        "inv_key": make_invoice_key("gulf", "inv-1"),
    }
