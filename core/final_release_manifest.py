import json
from pathlib import Path

def write_final_manifest(phase_max: int = 6785, out_path: str = "exports/FINAL_RELEASE_MANIFEST.json") -> Path:
    dest = Path(out_path)
    dest.parent.mkdir(parents=True, exist_ok=True)
    payload = {
        "repo": "prishhukeshari/boq-quote-comparator",
        "suite": "v28_final",
        "phase_range": f"1-{int(phase_max)}",
        "sender": "Priyansh",
        "status": "COMPLETE",
    }
    dest.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    return dest
