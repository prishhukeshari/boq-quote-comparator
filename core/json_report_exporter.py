import json
from pathlib import Path

def export_json_report(payload: dict, out_path: str = "exports/enterprise_report.json") -> Path:
    dest = Path(out_path)
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(json.dumps(payload, indent=2, default=str), encoding="utf-8")
    return dest
