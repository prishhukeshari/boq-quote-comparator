import hashlib
import json
from pathlib import Path

def write_release_checksum(phase_max: int = 5785, out_path: str = "exports/v27_checksum.json") -> Path:
    dest = Path(out_path)
    dest.parent.mkdir(parents=True, exist_ok=True)
    digest = hashlib.sha256(f"v27:{int(phase_max)}:Priyansh".encode("utf-8")).hexdigest()
    payload = {"suite": "v27", "phase_max": int(phase_max), "sha256": digest}
    dest.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    return dest
