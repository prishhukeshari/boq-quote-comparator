import json
from pathlib import Path
import pandas as pd

def summarize_tender_index(path: str | Path = "data/tender_index.json") -> dict:
    p = Path(path)
    if not p.exists() or p.stat().st_size == 0:
        return {"tenders": 0, "total_quoted": 0.0, "currencies": []}
    rows = json.loads(p.read_text(encoding="utf-8"))
    if not rows:
        return {"tenders": 0, "total_quoted": 0.0, "currencies": []}
    df = pd.DataFrame(rows)
    df["total_quoted"] = pd.to_numeric(df.get("total_quoted", 0), errors="coerce").fillna(0.0)
    return {
        "tenders": int(len(df)),
        "total_quoted": round(float(df["total_quoted"].sum()), 2),
        "currencies": sorted(df.get("currency", pd.Series(dtype=str)).dropna().unique().tolist()),
    }
