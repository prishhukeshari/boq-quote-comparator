import json
from datetime import datetime, timezone
from pathlib import Path

def append_erp_audit(system: str, tender_id: str, status: str, path: str = "exports/erp_audit.json") -> Path:
    dest = Path(path)
    dest.parent.mkdir(parents=True, exist_ok=True)
    rows = json.loads(dest.read_text(encoding="utf-8")) if dest.exists() and dest.stat().st_size > 0 else []
    rows.append({"ts_utc": datetime.now(timezone.utc).isoformat(), "system": system, "tender_id": tender_id, "status": status})
    dest.write_text(json.dumps(rows, indent=2), encoding="utf-8")
    return dest
