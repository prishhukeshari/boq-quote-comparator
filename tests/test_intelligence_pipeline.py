import pandas as pd
from core.pipeline_runner import run_intelligence_pipeline

def test_pipeline_end_to_end():
    boq = pd.DataFrame([{"item_code": "BOQ-1", "description": "ASTM A106 Pipe DN100", "unit": "M", "qty": 10}])
    quotes = pd.DataFrame([{"item_id": "1", "supplier": "SuppA", "description": "Pipe DN100 ASTM A106", "unit": "M", "qty": 10, "unit_rate": 12.0}, {"item_id": "1", "supplier": "SuppB", "description": "Pipe DN100 ASTM A106", "unit": "M", "qty": 10, "unit_rate": 15.0}])
    offers = pd.DataFrame([{"supplier": "SuppA", "base_price": 120.0, "payment_days": 45, "warranty_months": 18, "delivery_weeks": 3}, {"supplier": "SuppB", "base_price": 150.0, "payment_days": 60, "warranty_months": 24, "delivery_weeks": 2}])
    res = run_intelligence_pipeline(boq, quotes, offers, currency="KWD")
    assert res["kpis"]["supplier_count"] == 2
    assert not res["playbook"].empty
