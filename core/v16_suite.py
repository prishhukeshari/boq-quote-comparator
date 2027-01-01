import pandas as pd
from core.bond_escalation import flag_bond_escalation
from core.boq_completeness import check_boq_completeness
from core.delivery_sla = __import__("core.lead_time_sla", fromlist=["evaluate_delivery_sla"]).evaluate_delivery_sla
from core.invoice_aging import bucket_invoice_aging
from core.outlier_digest import summarize_outliers
from core.outreach_cap_guard import enforce_daily_cap
from core.reply_sentiment import score_reply_intent
from core.tax_clearance_sync import check_tax_clearance
from core.tender_margin_est import estimate_gross_margin

def run_v16_checks() -> dict:
    boq = pd.DataFrame([{"item_code": "1", "description": "MV Cable 11kV", "qty": 100}])
    inv = bucket_invoice_aging(pd.DataFrame([{"invoice_id": "INV-1", "days_overdue": 15}]))
    return {
        "bond_esc": flag_bond_escalation(10, 100000),
        "tax": check_tax_clearance(30),
        "outliers": summarize_outliers(pd.DataFrame([{"iqr_flag": "HIGH"}])),
        "sla": evaluate_delivery_sla(4.0, 6.0),
        "intent": score_reply_intent("Can we run a pilot?"),
        "inv_bucket": str(inv.loc[0, "bucket"]),
        "boq_complete": check_boq_completeness(boq)["complete"],
        "quota": enforce_daily_cap(10, 2, 7),
        "margin": estimate_gross_margin(1500, 300),
    }
