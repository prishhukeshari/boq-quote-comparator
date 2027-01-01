import pandas as pd
from core.dynamic_offers import build_offers_from_quotes
from core.outreach_stage_updater import advance_lead_stage
from core.retainer_fx import convert_retainer_quote
from core.supplier_sla_tier import classify_supplier_sla
from core.tender_digest import build_tender_digest
from core.v8_suite import run_v8_checks

def test_phases_256_to_305():
    q = pd.DataFrame([{"item_id": "1", "supplier": "A", "qty": 10, "unit_rate": 25.0}])
    offers = build_offers_from_quotes(q)
    assert float(offers.loc[0, "base_price"]) == 250.0
    assert convert_retainer_quote(100, "USD")["converted_amount"] == 100.0
    assert classify_supplier_sla(2, 24) == "PLATINUM"
    updated = advance_lead_stage(pd.DataFrame([{"Email": "a@kw.com", "Outreach_Stage": "New", "Last_Sent_Date": ""}]), "a@kw.com", "Sent_1", "2027-01-01")
    assert updated.loc[0, "Outreach_Stage"] == "Sent_1"
    digest = build_tender_digest("T-1", "KWD", {"total_quoted": 250, "best_value_supplier": "A", "split_savings": 0}, {"risk_level": "LOW", "risk_score": 0})
    assert "T-1" in digest
    assert run_v8_checks(q)["offers_count"] == 1
