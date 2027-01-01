import sqlite3
from pathlib import Path

def get_sqlite_summary(db_path: str = "price_history.db") -> dict:
    p = Path(db_path)
    if not p.exists():
        return {"exists": False, "size_bytes": 0, "table_count": 0}
    conn = sqlite3.connect(str(p))
    try:
        cnt = conn.execute("SELECT COUNT(*) FROM sqlite_master WHERE type='table';").fetchone()[0]
        return {"exists": True, "size_bytes": int(p.stat().st_size), "table_count": int(cnt)}
    finally:
        conn.close()
