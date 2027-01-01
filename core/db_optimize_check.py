import sqlite3
from pathlib import Path

def check_sqlite_tables_ready(db_path: str = "price_history.db") -> dict:
    p = Path(db_path)
    if not p.exists():
        return {"exists": False, "ready": False, "tables": []}
    conn = sqlite3.connect(str(p))
    try:
        tables = [str(r[0]) for r in conn.execute("SELECT name FROM sqlite_master WHERE type='table' ORDER BY name;").fetchall()]
        return {"exists": True, "ready": len(tables) > 0, "tables": tables}
    finally:
        conn.close()
