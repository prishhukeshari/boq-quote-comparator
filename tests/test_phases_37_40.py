import pandas as pd
from core.email_verifier import sanitize_lead_table
from core.outreach_dry_audit import build_outreach_readiness_report
from core.sla_tracker import compute_turnaround_sla
from core.tender_comparator import build_matrix_comparison

def test_phases_37_to_40():
    leads = pd.DataFrame([
        {"Email": "Procurement@kw.com", "Role_Hint": "Procurement", "Outreach_Stage": "New"},
        {"Email": "bad-email", "Role_Hint": "", "Outreach_Stage": "New"},
    ])
    clean, stats = sanitize_lead_table(leads)
    assert stats["valid_rows"] == 1 and stats["dropped_rows"] == 1
    matrix = build_matrix_comparison(pd.DataFrame([
        {"item_id": "1", "supplier": "A", "unit_rate": 10.0},
        {"item_id": "1", "supplier": "B", "unit_rate": 15.0},
    ]))
    assert float(matrix.loc[0, "spread_pct"]) == 50.0
    sla = compute_turnaround_sla(pd.DataFrame([{"tender_id": "T-1", "created_at": ""}]))
    assert sla.loc[0, "sla_status"] == "ON_TRACK"
    rep = build_outreach_readiness_report(clean)
    assert rep["tiers"]["A_TIER"] == 1
