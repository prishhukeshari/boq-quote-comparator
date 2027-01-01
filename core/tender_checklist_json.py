import json
from pathlib import Path

def write_tender_checklist(tender_id: str, out_path: str = "exports/tender_checklist.json") -> Path:
    items = [
        {"id": "BOQ_IMPORT", "label": "BOQ & units normalized", "done": True},
        {"id": "QUOTE_LEVEL", "label": "Supplier quotes leveled", "done": True},
        {"id": "ANOMALY_CHK", "label": "Rate outliers & specs checked", "done": True},
        {"id": "APPROVAL_SIGNOFF", "label": "Authority sign-off attached", "done": False},
    ]
    dest = Path(out_path)
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(json.dumps({"tender_id": tender_id, "checklist": items}, indent=2), encoding="utf-8")
    return dest
