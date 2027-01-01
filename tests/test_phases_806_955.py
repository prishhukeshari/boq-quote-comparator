import pandas as pd
from core.bond_escalation import flag_bond_escalation
from core.boq_completeness import check_boq_completeness
from core.erp_audit_trail import append_erp_audit
from core.invoice_aging import bucket_invoice_aging
from core.lead_time_sla import evaluate_delivery_sla
from core.outlier_digest import summarize_outliers
from core.outreach_cap_guard import enforce_daily_cap
from core.reply_sentiment import score_reply_intent
from core.tax_clearance_sync import check_tax_clearance
from core.tender_margin_est import estimate_gross_margin
from core.v16_suite import run_v16_checks

def test_phases_806_to_955(tmp_path):
    assert flag_bond_escalation(10, 100000)["escalate"] is True
    assert check_tax_clearance(-1)["compliant"] is False
    assert summarize_outliers(pd.DataFrame([{"iqr_flag": "HIGH"}, {"iqr_flag": "LOW"}]))["total"] == 2
    assert evaluate_delivery_sla(8.0, 6.0)["slip_weeks"] == 2.0
    assert score_reply_intent("Please unsubscribe")["intent"] == "OPT_OUT"
    assert bucket_invoice_aging(pd.DataFrame([{"invoice_id": "1", "days_overdue": 45}])).loc[0, "bucket"] == "31-60d"
    assert check_boq_completeness(pd.DataFrame([{"description": "Cable", "qty": 10}]))["complete"] is True
    assert enforce_daily_cap(10, 5, 7)["allowed"] == 2
    assert estimate_gross_margin(1000, 250)["gross_profit"] == 750.0
    audit = append_erp_audit("SAP", "T-955", "OK", str(tmp_path / "audit.json"))
    assert audit.exists()
    assert run_v16_checks()["boq_complete"] is True
