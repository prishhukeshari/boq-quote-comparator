import json
from pathlib import Path
from core.master_suite import run_full_enterprise_suite
from core.html_brief_exporter import export_html_brief
from core.rfq_matrix_exporter import export_rfq_matrix

def package_tender_deliverables(tender_id: str, boq_df, quotes_df, offers_df, currency: str = "KWD") -> dict:
    suite = run_full_enterprise_suite(tender_id, boq_df, quotes_df, offers_df, currency=currency)
    kpis = suite["pipeline"]["kpis"]
    issues = int((~suite["compliance"]["compliant"]).sum()) if not suite["compliance"].empty else 0
    html_path = export_html_brief(tender_id, currency, kpis, issues, f"exports/{tender_id}_brief.html")
    matrix_path = export_rfq_matrix(quotes_df, f"exports/{tender_id}_matrix.csv")
    manifest = {"tender_id": tender_id, "currency": currency, "kpis": kpis, "artifacts": {**suite["artifacts"], "html": str(html_path), "matrix": str(matrix_path)}}
    out = Path(f"exports/{tender_id}_package.json")
    out.write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    manifest["package_json"] = str(out)
    return manifest
