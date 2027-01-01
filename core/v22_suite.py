import pandas as pd
from core.bond_claim_check import evaluate_bond_claim
from core.boq_currency_tag import normalize_currency_code
from core.boq_rate_outlier_pct import compute_outlier_share
from core.fx_band_check import is_within_fx_band
from core.invoice_po_match import check_po_balance
from core.mobilization_check import check_mobilization_ready
from core.outreach_retry_rule import should_retry_send
from core.proposal_log import build_proposal_entry
from core.rating_decay import apply_rating_decay
from core.scope_creep_guard import detect_scope_creep
from core.signoff_digest import render_signoff_digest
from core.tender_bid_window import validate_bid_window
from core.vendor_tier_cap import cap_supplier_allocation

def run_v22_checks() -> dict:
    df = pd.DataFrame([{"iqr_flag": "OK"}, {"iqr_flag": "HIGH"}])
    return {
        "bond_claim": evaluate_bond_claim(5000, 10000, 3),
        "mob_ready": check_mobilization_ready(True, True, True)["ready"],
        "creep": detect_scope_creep(100, 110),
        "decay": apply_rating_decay(90.0, 2),
        "proposal_stage": build_proposal_entry("EPC", "a@kw.com", 25000)["stage"],
        "fx_band": is_within_fx_band(3.25, 3.15, 3.35),
        "digest_ok": "APPROVED" in render_signoff_digest("T-2585", True, ["QS"]),
        "outlier_pct": compute_outlier_share(df),
        "tier_cap": cap_supplier_allocation(85.0, 70.0),
        "window_ok": validate_bid_window(10),
        "retry": should_retry_send(1, 3, False),
        "po_bal": check_po_balance(1000, 400, 300),
        "ccy": normalize_currency_code("omr"),
    }
