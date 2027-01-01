import json
from pathlib import Path

def write_audit_events(events: list[dict], out_path: str = "exports/audit_events.json") -> Path:
    dest = Path(out_path)
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(json.dumps(list(events or []), indent=2), encoding="utf-8")
    return dest
