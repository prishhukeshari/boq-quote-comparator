import pandas as pd
from core.dynamic_offers import build_offers_from_quotes
from core.outreach_stage_updater import advance_lead_stage
from core.retainer_fx import convert_retainer_quote
from core.supplier_sla_tier import classify_supplier_sla
from core.tender_digest import build_tender_digest

def run_v8_checks(quotes_df: pd.DataFrame | None = None) -> dict:
    q = quotes_df if quotes_df is not None else pd.DataFrame([
        {"item_id": "1", "supplier": "Gulf Cable", "qty": 100, "unit_rate": 18.5},
        {"item_id": "1", "supplier": "Al-Noor MEP", "qty": 100, "unit_rate": 21.0},
    ])
    offers = build_offers_from_quotes(q)
    leads = advance_lead_stage(pd.DataFrame([{"Email": "bids@kw.com", "Outreach_Stage": "New", "Last_Sent_Date": ""}]), "bids@kw.com", "Sent_1", "2027-01-01")
    return {
        "offers_count": int(len(offers)),
        "retainer_kwd": convert_retainer_quote(1500, "KWD"),
        "sla_tier": classify_supplier_sla(3, 24),
        "lead_stage": str(leads.loc[0, "Outreach_Stage"]),
        "digest": build_tender_digest("TND-305", "KWD", {"total_quoted": 1850, "best_value_supplier": "Gulf Cable", "split_savings": 0}, {"risk_level": "LOW", "risk_score": 10}),
    }
