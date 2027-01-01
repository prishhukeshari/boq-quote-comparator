import pandas as pd
from core.bond_validity_matrix import classify_bond_health
from core.boq_cost_rollup import rollup_by_category
from core.boq_unit_coverage import summarize_uom_coverage
from core.db_index_check import list_sqlite_indexes
from core.export_summary_txt import write_summary_text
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
from core.v21_suite import run_v21_checks

def test_phases_1836_to_2185(tmp_path):
    assert classify_bond_health(-2, 5.0)["state"] == "EXPIRED"
    assert evaluate_retention_release(False, 1, False)["can_release"] is False
    quotes = pd.DataFrame([
        {"item_id": "1", "supplier": "A", "unit_rate": 10.0},
        {"item_id": "1", "supplier": "B", "unit_rate": 10.0},
        {"item_id": "1", "supplier": "C", "unit_rate": 90.0},
    ])
    assert bool(flag_rate_jumps(quotes).loc[2, "flagged"]) is True
    assert score_local_content(25.0, 35.0)["meets_target"] is False
    rec = build_quote_intake_record("EPC", "A@KW.COM", "OMR", 1200)
    assert rec["email"] == "a@kw.com" and rec["currency"] == "OMR"
    assert verify_invoice_tax(100.0, 5.0, 5.0)["valid"] is True
    assert check_phase_gate(2185, True, "Priyansh")["ready"] is True
    assert list_sqlite_indexes(str(tmp_path / "missing.db")) == []
    uom = summarize_uom_coverage(pd.DataFrame([{"uom": "EA"}, {"uom": ""}]))
    assert uom["missing_uom"] == 1
    assert assign_risk_tier(True, 0, 95.0) == "HIGH_RISK"
    assert count_bids_per_item(quotes) == {"1": 3}
    assert is_within_gulf_window(22) is False
    assert compute_cross_rate(10.0, 2.6, 1.0) == 26.0
    boq = pd.DataFrame([{"category": "CIVIL", "qty": 5, "unit_rate": 20.0}])
    assert float(rollup_by_category(boq).loc[0, "total_cost"]) == 100.0
    out = write_summary_text("T-2185", ["All clear"], str(tmp_path / "s.txt"))
    assert out.exists()
    assert run_v21_checks()["gate"]["ready"] is True
