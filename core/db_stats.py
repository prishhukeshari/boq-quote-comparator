import sqlite3
from pathlib import Path

def get_history_db_stats(db_path: str | Path = "data/price_history.db") -> dict:
    p = Path(db_path)
    if not p.exists():
        return {"exists": False, "rows": 0}
    with sqlite3.connect(p) as conn:
        cnt = conn.execute("SELECT COUNT(*) FROM item_price_history").fetchone()[0]
    return {"exists": True, "rows": int(cnt)}
