from pathlib import Path
from core.executive_summary_md import render_executive_brief

def export_html_brief(tender_id: str, currency: str, kpis: dict, compliance_issues: int = 0, out_path: str = "exports/executive_brief.html") -> Path:
    md = render_executive_brief(tender_id, currency, kpis, compliance_issues).replace("\n", "<br>\n")
    html = f"<!doctype html><html><head><meta charset='utf-8'><title>{tender_id}</title></head><body><main>{md}</main></body></html>"
    dest = Path(out_path)
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(html, encoding="utf-8")
    return dest
