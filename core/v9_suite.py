import pandas as pd
from core.boq_reconciler import reconcile_boq_totals
from core.suppression_sync import filter_suppressed_leads
from core.validity_guard import flag_expiring_quotes
from core.variation_order import summarize_variation_orders

def run_v9_checks(boq_df: pd.DataFrame | None = None, quotes_df: pd.DataFrame | None = None) -> dict:
    boq = boq_df if boq_df is not None else pd.DataFrame([{"item_code": "BOQ-1", "qty": 100}])
    quotes = quotes_df if quotes_df is not None else pd.DataFrame([{"item_id": "BOQ-1", "supplier": "Gulf Cable", "qty": 100, "unit_rate": 18.5}])
    offers = pd.DataFrame([{"supplier": "Gulf Cable", "validity_days": 10}])
    vos = pd.DataFrame([{"vo_id": "VO-1", "amount": 500.0, "status": "APPROVED"}])
    leads = pd.DataFrame([{"Email": "a@kw.com"}, {"Email": "optout@kw.com"}])
    clean_leads, removed = filter_suppressed_leads(leads, {"optout@kw.com"})
    return {
        "reconciliation": reconcile_boq_totals(boq, quotes),
        "expiring_count": int(flag_expiring_quotes(offers)["expiring_soon"].sum()),
        "vo_summary": summarize_variation_orders(vos),
        "active_leads": int(len(clean_leads)),
        "suppressed_removed": removed,
    }
