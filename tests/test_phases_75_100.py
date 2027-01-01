import pandas as pd
from core.escalation_guard import flag_price_escalation
from core.retainer_tiers import recommend_retainer_tier
from core.sensitivity_analysis import run_weight_sensitivity
from core.tender_validator import validate_tender_inputs
from core.warranty_scorer import score_warranty

def test_phases_75_to_100():
    boq = pd.DataFrame([{"item_code": "1", "description": "Pipe"}])
    q = pd.DataFrame([{"item_id": "1", "supplier": "A", "unit_rate": 10}])
    offers = pd.DataFrame([
        {"supplier": "A", "base_price": 100, "payment_days": 30, "warranty_months": 12, "delivery_weeks": 4},
        {"supplier": "B", "base_price": 120, "payment_days": 60, "warranty_months": 24, "delivery_weeks": 2},
    ])
    assert validate_tender_inputs(boq, q, offers)["valid"]
    assert len(run_weight_sensitivity(offers)) == 3
    assert flag_price_escalation(pd.DataFrame([{"supplier": "A", "delta_pct": 20.0}])).loc[0, "escalated"]
    assert score_warranty(offers, 24).loc[1, "warranty_ratio"] == 1.0
    assert recommend_retainer_tier(6, 250000)["monthly_usd"] == 1500
