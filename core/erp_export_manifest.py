import json
from pathlib import Path

def write_erp_manifest(tender_id: str, systems: list[str], out_path: str = "exports/erp_manifest.json") -> Path:
    dest = Path(out_path)
    dest.parent.mkdir(parents=True, exist_ok=True)
    payload = {"tender_id": tender_id, "systems": list(systems), "count": len(systems)}
    dest.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    return dest
