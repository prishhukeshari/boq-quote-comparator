import json
from pathlib import Path
import pandas as pd

def summarize_savings_ledger(path: str | Path = "data/savings_ledger.json") -> dict:
    p = Path(path)
    if not p.exists() or p.stat().st_size == 0:
        return {"entries": 0, "total_savings": 0.0}
    rows = json.loads(p.read_text(encoding="utf-8"))
    if not rows:
        return {"entries": 0, "total_savings": 0.0}
    df = pd.DataFrame(rows)
    vals = pd.to_numeric(df.get("total_savings", 0), errors="coerce").fillna(0.0)
    return {"entries": int(len(df)), "total_savings": round(float(vals.sum()), 3)}
