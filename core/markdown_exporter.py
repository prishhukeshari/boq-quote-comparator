from pathlib import Path
from core.executive_summary_md import render_executive_brief

def export_executive_markdown(tender_id: str, currency: str, kpis: dict, compliance_issues: int = 0, out_path: str = "exports/executive_brief.md") -> Path:
    dest = Path(out_path)
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(render_executive_brief(tender_id, currency, kpis, compliance_issues), encoding="utf-8")
    return dest
