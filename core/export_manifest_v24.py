import json
from pathlib import Path

def write_v24_manifest(phase_max: int = 3385, out_path: str = "exports/v24_manifest.json") -> Path:
    dest = Path(out_path)
    dest.parent.mkdir(parents=True, exist_ok=True)
    payload = {"suite": "v24", "phase_max": int(phase_max), "sender": "Priyansh"}
    dest.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    return dest
