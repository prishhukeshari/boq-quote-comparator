import json
from pathlib import Path
from core.db_backup import backup_sqlite_db
from core.demo_dataset import sample_gcc_tender
from core.master_suite import run_full_enterprise_suite
from core.tender_risk_index import compute_tender_risk_score

def run_v6_readiness(tender_id: str = "TND-V6-205", currency: str = "KWD") -> dict:
    boq, quotes, offers = sample_gcc_tender()
    suite = run_full_enterprise_suite(tender_id, boq, quotes, offers, currency=currency)
    issues = int((~suite["compliance"]["compliant"]).sum()) if not suite["compliance"].empty else 0
    anom = int((suite["anomalies"]["anomaly_flag"] != "OK").sum()) if not suite["anomalies"].empty else 0
    risk = compute_tender_risk_score(anom, issues, False, False)
    bk = backup_sqlite_db()
    summary = {"tender_id": tender_id, "currency": currency, "risk": risk, "backup": str(bk) if bk else None, "artifacts": suite["artifacts"]}
    out = Path("exports/v6_readiness.json")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(summary, indent=2), encoding="utf-8")
    return summary
