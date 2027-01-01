import json
from datetime import datetime, timezone
from pathlib import Path
AUDIT_PATH = Path("data/audit_log.json")
STAGES = ["DRAFT","PROCUREMENT_REVIEW","MANAGER_APPROVED","FINANCE_APPROVED","LOCKED"]
def log_audit_event(tender_id: str, actor: str, role: str, action: str, notes: str = "", path: Path = AUDIT_PATH) -> dict:
    path.parent.mkdir(parents=True, exist_ok=True)
    hist = json.loads(path.read_text(encoding="utf-8")) if path.exists() and path.stat().st_size>0 else []
    ev = {"timestamp":datetime.now(timezone.utc).isoformat(),"tender_id":tender_id,"actor":actor,"role":role,"action":action,"notes":notes}
    hist.append(ev); path.write_text(json.dumps(hist, indent=2), encoding="utf-8"); return ev
def can_transition(current_stage: str, next_stage: str) -> bool:
    return current_stage in STAGES and next_stage in STAGES and STAGES.index(next_stage) == STAGES.index(current_stage)+1
