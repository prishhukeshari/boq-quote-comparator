import json
from datetime import datetime, timezone
from pathlib import Path

def append_tender_index(tender_id: str, currency: str, total_quoted: float, best_supplier: str, path: str = "data/tender_index.json") -> Path:
    dest = Path(path)
    dest.parent.mkdir(parents=True, exist_ok=True)
    rows = json.loads(dest.read_text(encoding="utf-8")) if dest.exists() and dest.stat().st_size > 0 else []
    rows.append({"ts_utc": datetime.now(timezone.utc).isoformat(), "tender_id": tender_id, "currency": currency, "total_quoted": total_quoted, "best_supplier": best_supplier})
    dest.write_text(json.dumps(rows, indent=2), encoding="utf-8")
    return dest
