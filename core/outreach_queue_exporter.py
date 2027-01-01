from pathlib import Path
import pandas as pd
from core.follow_up_scheduler import build_follow_up_queue

def export_follow_up_queue(leads_df: pd.DataFrame, out_path: str = "exports/follow_up_queue.csv") -> Path:
    dest = Path(out_path)
    dest.parent.mkdir(parents=True, exist_ok=True)
    q = build_follow_up_queue(leads_df)
    q.to_csv(dest, index=False)
    return dest
