import json
from pathlib import Path

def write_signoff_bundle(tender_id: str, approvers: list[str], out_path: str = "exports/signoff_v26.json") -> Path:
    dest = Path(out_path)
    dest.parent.mkdir(parents=True, exist_ok=True)
    payload = {"tender_id": str(tender_id), "approvers": list(approvers or []), "sender": "Priyansh"}
    dest.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    return dest
