import pandas as pd
from core.anomaly_detector import detect_boq_anomalies
from core.boq_completeness import audit_boq_completeness
from core.contract_checker import validate_tender_compliance
from core.csv_pack_exporter import export_result_csvs
from core.discount_analyzer import summarize_discounts
from core.excel_exporter import export_intelligence_workbook
from core.health_check import run_system_health_check
from core.json_snapshot import save_run_snapshot
from core.lead_time_risk import flag_delivery_risks
from core.markdown_exporter import export_executive_markdown
from core.payment_terms_scorer import score_payment_terms
from core.pipeline_runner import run_intelligence_pipeline
from core.release_manifest import write_release_manifest
from core.supplier_scorecard import score_suppliers

def run_full_enterprise_suite(tender_id: str, boq_df: pd.DataFrame, quotes_df: pd.DataFrame, offers_df: pd.DataFrame, currency: str = "KWD") -> dict:
    health = run_system_health_check(".")
    res = run_intelligence_pipeline(boq_df, quotes_df, offers_df, currency=currency)
    anomalies = detect_boq_anomalies(quotes_df)
    scorecard = score_suppliers(quotes_df, anomalies)
    compliance = validate_tender_compliance(offers_df)
    completeness = audit_boq_completeness(boq_df, quotes_df)
    discounts = summarize_discounts(offers_df)
    terms = score_payment_terms(offers_df)
    risks = flag_delivery_risks(offers_df)
    issues = int((~compliance["compliant"]).sum()) if not compliance.empty else 0
    xlsx = export_intelligence_workbook(res, f"exports/{tender_id}_report.xlsx")
    md = export_executive_markdown(tender_id, currency, res["kpis"], issues, f"exports/{tender_id}_brief.md")
    csvs = export_result_csvs(res, f"exports/{tender_id}_csv")
    snap = save_run_snapshot(res, f"exports/{tender_id}_snapshot.json")
    manifest = write_release_manifest("v2.54", "exports/release_manifest.json")
    return {
        "health": health, "pipeline": res, "anomalies": anomalies, "scorecard": scorecard,
        "compliance": compliance, "completeness": completeness, "discounts": discounts,
        "terms": terms, "risks": risks, "artifacts": {"xlsx": str(xlsx), "md": str(md), "csv_count": len(csvs), "snapshot": str(snap), "manifest": str(manifest)},
    }
