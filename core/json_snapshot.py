import json
from pathlib import Path
import pandas as pd

def save_run_snapshot(result: dict, out_path: str = "exports/last_run_snapshot.json") -> Path:
    p = Path(out_path)
    p.parent.mkdir(parents=True, exist_ok=True)
    payload = {
        "currency": result.get("currency", "KWD"),
        "kpis": result.get("kpis", {}),
        "split": result.get("split", {}),
        "counts": {
            k: int(len(v)) if isinstance(v, pd.DataFrame) else 0
            for k, v in result.items()
            if isinstance(v, pd.DataFrame)
        },
    }
    p.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    return p
