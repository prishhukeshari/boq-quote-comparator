import json
from datetime import datetime, timezone
from pathlib import Path

def append_send_event(email: str, stage: str, sender: str = "Priyansh", path: str = "data/send_ledger.json") -> Path:
    dest = Path(path)
    dest.parent.mkdir(parents=True, exist_ok=True)
    rows = json.loads(dest.read_text(encoding="utf-8")) if dest.exists() and dest.stat().st_size > 0 else []
    rows.append({"ts_utc": datetime.now(timezone.utc).isoformat(), "email": str(email).strip().lower(), "stage": stage, "sender": sender})
    dest.write_text(json.dumps(rows, indent=2), encoding="utf-8")
    return dest
