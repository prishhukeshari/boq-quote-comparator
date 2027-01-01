import pandas as pd
from core.freight_estimator import estimate_sea_freight
from core.fx_drift_guard import detect_fx_drift
from core.outreach_templates import render_cold_pitch
from core.packing_summary import summarize_packing
from core.reply_classifier import classify_reply_text
from core.sla_penalty import calculate_ld_penalty
from core.tender_risk_index import compute_tender_risk_score

def test_phases_166_to_205():
    assert estimate_sea_freight(2000, 100, 10)["total_freight_usd"] == 220.0
    assert detect_fx_drift(3.25, 3.40, 3.0)["alert"]
    assert summarize_packing(pd.DataFrame([{"packages": 3, "weight_kg": 450}]))["total_weight_kg"] == 450.0
    assert calculate_ld_penalty(100000, 4, 0.5, 10.0)["penalty_amount"] == 2000.0
    assert compute_tender_risk_score(1, 0, False, False)["risk_level"] == "LOW"
    assert classify_reply_text("Can we schedule a pilot call?") == "HOT_LEAD"
    assert "Priyansh" in render_cold_pitch("Kuwait EPC")
