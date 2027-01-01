import pandas as pd
from core.discount_analyzer import summarize_discounts
from core.lead_time_risk import flag_delivery_risks
from core.payment_terms_scorer import score_payment_terms
from core.quote_diff import diff_supplier_quotes

def test_phases_45_to_54():
    offers = pd.DataFrame([
        {"supplier": "A", "base_price": 1000, "discount_pct": 10, "payment_days": 60, "delivery_weeks": 2},
        {"supplier": "B", "base_price": 1200, "discount_pct": 0, "payment_days": 15, "delivery_weeks": 10},
    ])
    assert float(summarize_discounts(offers).loc[0, "discount_value"]) == 100.0
    assert score_payment_terms(offers).loc[0, "terms_tier"] == "FAVORABLE"
    assert flag_delivery_risks(offers, max_weeks=6).loc[1, "delay_risk"] == "HIGH"
    prev = pd.DataFrame([{"item_id": "1", "supplier": "A", "unit_rate": 10.0}])
    curr = pd.DataFrame([{"item_id": "1", "supplier": "A", "unit_rate": 12.0}])
    assert float(diff_supplier_quotes(prev, curr).loc[0, "delta_pct"]) == 20.0
