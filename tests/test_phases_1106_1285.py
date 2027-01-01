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
from core.v18_suite import run_v18_checks

def test_phases_1106_to_1285():
    quotes = pd.DataFrame([
        {"item_id": "1", "supplier": "A", "unit_rate": 10.0},
        {"item_id": "1", "supplier": "B", "unit_rate": 18.0},
    ])
    hl = build_matrix_highlights(quotes)
    assert set(hl["badge"]) == {"L1_BEST", "HIGH_RISK"}
    assert score_tender_risk(80.0, 4, True)["risk_level"] == "HIGH"
    assert check_supplier_credit(120000, 100000)["over_limit"] is True
    assert convert_qty(2, "KM", "M") == 2000.0
    assert build_meeting_slot("EPC", "a@kw.com", sender="Priyansh")["organizer"] == "Priyansh"
    assert split_tax_inclusive(105.0, 5.0)["net_amount"] == 100.0
    assert evaluate_release_gate(True, 1, True)["go_live"] is False
    assert find_duplicate_boq_codes(pd.DataFrame([{"item_code": "X"}, {"item_code": "X"}])) == ["X"]
    cov = build_coverage_summary(pd.DataFrame([{"item_code": "1"}, {"item_code": "2"}]), quotes)
    assert int(cov["covered"].sum()) == 1
    assert run_v18_checks()["gate"]["go_live"] is True
