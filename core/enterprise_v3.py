import pandas as pd
from core.audit_summary import load_audit_dataframe
from core.bundle_packager import package_tender_deliverables
from core.db_stats import get_history_db_stats
from core.json_report_exporter import export_json_report
from core.retainer_tiers import recommend_retainer_tier
from core.sensitivity_analysis import run_weight_sensitivity
from core.tender_index import append_tender_index
from core.tender_validator import validate_tender_inputs

def run_v3_enterprise(tender_id: str, boq_df: pd.DataFrame, quotes_df: pd.DataFrame, offers_df: pd.DataFrame, currency: str = "KWD", monthly_tenders: int = 6, avg_boq_usd: float = 250000.0) -> dict:
    validation = validate_tender_inputs(boq_df, quotes_df, offers_df)
    pkg = package_tender_deliverables(tender_id, boq_df, quotes_df, offers_df, currency=currency)
    sensitivity = run_weight_sensitivity(offers_df)
    tier = recommend_retainer_tier(monthly_tenders, avg_boq_usd)
    db_stats = get_history_db_stats()
    audit_df = load_audit_dataframe()
    kpis = pkg["kpis"]
    append_tender_index(tender_id, currency, float(kpis.get("total_quoted", 0.0)), str(kpis.get("best_value_supplier", "N/A")))
    report_path = export_json_report({"tender_id": tender_id, "validation": validation, "tier": tier, "package": pkg, "db_stats": db_stats}, f"exports/{tender_id}_v3.json")
    return {"validation": validation, "package": pkg, "sensitivity": sensitivity, "tier": tier, "db_stats": db_stats, "audit_count": int(len(audit_df)), "report_json": str(report_path)}
