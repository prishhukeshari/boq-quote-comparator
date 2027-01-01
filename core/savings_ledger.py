import json
from datetime import datetime, timezone
from pathlib import Path

def record_savings(tender_id: str, split_savings: float, negotiation_savings: float, currency: str = "KWD", path: str = "data/savings_ledger.json") -> Path:
    dest = Path(path)
    dest.parent.mkdir(parents=True, exist_ok=True)
    rows = json.loads(dest.read_text(encoding="utf-8")) if dest.exists() and dest.stat().st_size > 0 else []
    rows.append({"ts_utc": datetime.now(timezone.utc).isoformat(), "tender_id": tender_id, "currency": currency, "split_savings": round(float(split_savings), 3), "negotiation_savings": round(float(negotiation_savings), 3), "total_savings": round(float(split_savings) + float(negotiation_savings), 3)})
    dest.write_text(json.dumps(rows, indent=2), encoding="utf-8")
    return dest
