import pandas as pd
from core.anomaly_detector import detect_boq_anomalies
from core.currency_fx import convert_currency
from core.rfq_generator import build_clarification_rfq
from core.supplier_scorecard import score_suppliers
from core.webhook_notifier import build_alert_payload

def test_phases_17_to_23():
    q = pd.DataFrame([
        {"item_id": "1", "supplier": "A", "unit_rate": 100.0},
        {"item_id": "1", "supplier": "B", "unit_rate": 105.0},
        {"item_id": "1", "supplier": "C", "unit_rate": 35.0},
    ])
    anom = detect_boq_anomalies(q)
    assert "ABNORMALLY_LOW" in anom["anomaly_flag"].values
    sc = score_suppliers(q, anom)
    assert len(sc) == 3
    assert convert_currency(100, "KWD", "USD") == 325.0
    msg = build_clarification_rfq("C", "TND-9", [{"item_id": "1", "flag": "ABNORMALLY_LOW", "rate": 35.0}])
    assert "TND-9" in msg
    payload = build_alert_payload("TND-9", {"total_quoted": 240.0, "best_value_supplier": "A"}, 1)
    assert payload["high_risk_flags"] == 1
