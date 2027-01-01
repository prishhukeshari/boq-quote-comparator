import pandas as pd
from core.bond_validity_matrix import classify_bond_health
from core.boq_cost_rollup import rollup_by_category
from core.boq_unit_coverage import summarize_uom_coverage
from core.fx_cross_rate import compute_cross_rate
from core.icv_score_check import score_local_content
from core.invoice_tax_audit import verify_invoice_tax
from core.outreach_window_check import is_within_gulf_window
from core.rate_variance_log import flag_rate_jumps
from core.release_gate_v21 import check_phase_gate
from core.reply_to_quote import build_quote_intake_record
from core.retention_guard import evaluate_retention_release
from core.supplier_risk_tier import assign_risk_tier
from core.tender_bid_count import count_bids_per_item

def run_v21_checks() -> dict:
    boq = pd.DataFrame([{"category": "MEP", "uom": "M", "qty": 10, "unit_rate": 20.0}])
    quotes = pd.DataFrame([
        {"item_id": "1", "supplier": "A", "unit_rate": 20.0},
        {"item_id": "1", "supplier": "B", "unit_rate": 21.0},
    ])
    return {
        "bond": classify_bond_health(45, 5.0),
        "retention": evaluate_retention_release(True, 0, True),
        "jumps": int(len(flag_rate_jumps(quotes))),
        "icv": score_local_content(38.0, 35.0),
        "intake_status": build_quote_intake_record("Kuwait EPC", "bids@kw.com", "KWD", 50000)["status"],
        "tax_ok": verify_invoice_tax(1000.0, 0.0, 0.0)["valid"],
        "gate": check_phase_gate(2185, True),
        "uom": summarize_uom_coverage(boq),
        "risk_tier": assign_risk_tier(False, 0, 92.0),
        "bid_counts": count_bids_per_item(quotes),
        "gulf_window": is_within_gulf_window(10),
        "cross_rate": compute_cross_rate(100.0, 3.25, 1.0),
        "rollup_rows": int(len(rollup_by_category(boq))),
    }
