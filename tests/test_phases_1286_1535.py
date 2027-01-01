import pandas as pd
from core.audit_bundle_meta import build_bundle_metadata
from core.bid_bond_ratio import compute_bond_pct
from core.bid_leveling import build_leveling_table
from core.boq_qty_delta import compute_qty_variance_pct
from core.boq_unit_audit import find_nonstandard_units
from core.capacity_check import evaluate_supplier_capacity
from core.db_snapshot import dump_table_counts
from core.escalation_index import compute_escalation_factor
from core.exclusions_parser import extract_exclusions
from core.fx_hedge_ratio import recommend_hedge_pct
from core.kpi_alert_rules import evaluate_kpi_alerts
from core.outreach_suppression import is_suppressed_lead
from core.po_checker import validate_po_terms
from core.quote_completeness import score_quote_completeness
from core.readiness_report import render_readiness_markdown
from core.sequence_throttler import plan_sequence_slots
from core.supplier_sla_score import compute_sla_score
from core.tender_phase_tag import normalize_phase
from core.v19_suite import run_v19_checks

def test_phases_1286_to_1535(tmp_path):
    q = pd.DataFrame([{"item_id": "1", "supplier": "B", "unit_rate": 20}, {"item_id": "1", "supplier": "A", "unit_rate": 15}])
    lvl = build_leveling_table(q)
    assert lvl.loc[0, "supplier"] == "A" and int(lvl.loc[0, "rank"]) == 1
    assert evaluate_supplier_capacity(2000000, 1000000)["overloaded"] is True
    assert len(extract_exclusions("- Exclude testing
- Include cable")) == 1
    assert compute_escalation_factor(100, 110, 0.5) == 1.05
    assert plan_sequence_slots(20, 7, 3)["batch_size"] == 7
    assert validate_po_terms(100, "KWD", 15)["ok"] is False
    assert "Blockers: None" in render_readiness_markdown("T-1", 95, [])
    assert dump_table_counts(str(tmp_path / "none.db"))["exists"] is False
    qv = compute_qty_variance_pct(pd.DataFrame([{"item_code": "1", "base_qty": 100, "revised_qty": 125}]))
    assert float(qv.loc[0, "var_pct"]) == 25.0
    assert compute_sla_score(100, 100, 100) == 100.0
    assert compute_bond_pct(1000, 10000) == 10.0
    assert is_suppressed_lead("A@KW.COM", ["a@kw.com"]) is True
    assert normalize_phase("unknown") == "DRAFT"
    assert recommend_hedge_pct(10000, 6.0) == 100.0
    assert find_nonstandard_units(pd.DataFrame([{"uom": "BOX"}])) == ["BOX"]
    assert score_quote_completeness(q, 2)["pct"] == 50.0
    assert build_bundle_metadata("b", 1535, "Priyansh")["author"] == "Priyansh"
    assert "LOW_BOQ_COVERAGE" in evaluate_kpi_alerts(50.0, 1.0, 1.0)
    assert run_v19_checks()["leveling_rows"] == 2
