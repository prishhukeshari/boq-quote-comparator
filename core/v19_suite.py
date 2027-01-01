import pandas as pd
from core.audit_bundle_meta import build_bundle_metadata
from core.bid_bond_ratio import compute_bond_pct
from core.bid_leveling import build_leveling_table
from core.boq_qty_delta import compute_qty_variance_pct
from core.boq_unit_audit import find_nonstandard_units
from core.capacity_check import evaluate_supplier_capacity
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

def run_v19_checks() -> dict:
    quotes = pd.DataFrame([
        {"item_id": "1", "supplier": "Gulf Cable", "unit_rate": 18.0},
        {"item_id": "1", "supplier": "Al-Noor MEP", "unit_rate": 19.5},
    ])
    lvl = build_leveling_table(quotes)
    return {
        "leveling_rows": int(len(lvl)),
        "capacity": evaluate_supplier_capacity(200000, 1000000),
        "exclusions": len(extract_exclusions("- Exclude civil excavation")),
        "escalation": compute_escalation_factor(100, 105),
        "slots": plan_sequence_slots(12, 7, 3),
        "po": validate_po_terms(5000, "KWD", 45),
        "report_ok": "T-1535" in render_readiness_markdown("T-1535", 92, []),
        "qty_var": int(len(compute_qty_variance_pct(pd.DataFrame([{"item_code": "1", "base_qty": 10, "revised_qty": 12}])))),
        "sla": compute_sla_score(95, 98, 90),
        "bond_pct": compute_bond_pct(5000, 100000),
        "suppressed": is_suppressed_lead("x@kw.com", {"x@kw.com"}),
        "phase": normalize_phase("leveling"),
        "hedge": recommend_hedge_pct(50000, 3.0),
        "bad_units": find_nonstandard_units(pd.DataFrame([{"uom": "EA"}])),
        "completeness": score_quote_completeness(quotes, 1),
        "meta_phase": build_bundle_metadata("v19", 1535)["phase_max"],
        "alerts": evaluate_kpi_alerts(95.0, 5.0, 1.0),
    }
