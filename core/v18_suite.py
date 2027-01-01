import pandas as pd
from core.boq_duplicate_items import find_duplicate_boq_codes
from core.credit_limit_guard import check_supplier_credit
from core.matrix_styler import build_matrix_highlights
from core.meeting_tracker import build_meeting_slot
from core.quote_coverage_matrix import build_coverage_summary
from core.readiness_gate import evaluate_release_gate
from core.risk_heatmap import score_tender_risk
from core.tax_split_calc import split_tax_inclusive
from core.unit_converter import convert_qty

def run_v18_checks() -> dict:
    boq = pd.DataFrame([{"item_code": "BOQ-1"}, {"item_code": "BOQ-2"}])
    quotes = pd.DataFrame([
        {"item_id": "BOQ-1", "supplier": "Gulf Cable", "unit_rate": 18.0},
        {"item_id": "BOQ-1", "supplier": "Al-Noor MEP", "unit_rate": 25.0},
    ])
    return {
        "matrix_rows": int(len(build_matrix_highlights(quotes))),
        "risk": score_tender_risk(10.0, 1, False),
        "credit": check_supplier_credit(40000, 100000),
        "qty_kg": convert_qty(1.5, "TON", "KG"),
        "meeting": build_meeting_slot("Kuwait EPC", "bids@kw.com")["status"],
        "tax": split_tax_inclusive(1000.0, 0.0),
        "gate": evaluate_release_gate(True, 0, True),
        "dups": find_duplicate_boq_codes(boq),
        "coverage_rows": int(len(build_coverage_summary(boq, quotes))),
    }
