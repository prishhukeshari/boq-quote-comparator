import json
from pathlib import Path
import pandas as pd

def load_audit_dataframe(path: str | Path = "data/audit_log.json") -> pd.DataFrame:
    p = Path(path)
    if not p.exists() or p.stat().st_size == 0:
        return pd.DataFrame(columns=["timestamp", "tender_id", "actor", "role", "action", "notes"])
    data = json.loads(p.read_text(encoding="utf-8"))
    return pd.DataFrame(data) if data else pd.DataFrame(columns=["timestamp", "tender_id", "actor", "role", "action", "notes"])
