import sqlite3
from pathlib import Path

def list_sqlite_indexes(db_path: str = "price_history.db") -> list[str]:
    p = Path(db_path)
    if not p.exists():
        return []
    conn = sqlite3.connect(str(p))
    try:
        rows = conn.execute("SELECT name FROM sqlite_master WHERE type='index' ORDER BY name;").fetchall()
        return [str(r[0]) for r in rows]
    finally:
        conn.close()
