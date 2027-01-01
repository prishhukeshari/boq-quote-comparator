import pandas as pd
from core.bounce_handler import suppress_bounced_leads
from core.budget_variance import compute_budget_variance
from core.escalation_matrix import resolve_approval_authority
from core.icv_local_content import score_local_content
from core.incoterms_adjuster import normalize_incoterm_price
from core.lc_cost_estimator import estimate_lc_fees
from core.outreach_throttle import compute_send_schedule
from core.performance_bond import calculate_bond_amount
from core.retention_calculator import compute_retention_schedule
from core.supplier_diversity import compute_concentration_risk
from core.v5_governance import run_v5_governance
from core.vat_tax_splitter import split_vat

def test_phases_126_to_165():
    assert estimate_lc_fees(10000)["total_lc_cost"] == 225.0
    assert compute_retention_schedule(10000)["retention_held"] == 1000.0
    assert calculate_bond_amount(10000, 10) == 1000.0
    assert normalize_incoterm_price(100, "FOB")["ddp_equivalent"] == 108.0
    assert split_vat(100, 5, False)["gross"] == 105.0
    assert resolve_approval_authority(300000)["level"] == "SENIOR_MGMT"
    bv = compute_budget_variance(pd.DataFrame([{"item_id": "1", "budget": 100, "quoted": 120}]))
    assert bv.loc[0, "status"] == "OVER_BUDGET"
    assert bool(score_local_content(pd.DataFrame([{"supplier": "A", "local_pct": 25}])).loc[0, "icv_compliant"])
    assert compute_concentration_risk(pd.DataFrame([{"supplier": "A", "amount": 80}, {"supplier": "B", "amount": 20}]))["high_concentration"]
    assert compute_send_schedule(4, 180) == [0, 180, 360, 540]
    cleaned, cnt = suppress_bounced_leads(pd.DataFrame([{"Email": "x@kw.com", "Outreach_Stage": "Sent_1"}]), {"x@kw.com"})
    assert cnt == 1 and cleaned.loc[0, "Outreach_Stage"] == "Bounced"
    gov = run_v5_governance("T-165", "Gulf Cable", "KWD", 50000, pd.DataFrame([{"description": "Pipe"}]), pd.DataFrame([{"description": "Pipe", "qty": 10, "unit": "M", "unit_rate": 10}]))
    assert gov["erp_sap"]["REF_DOC"] == "T-165"
