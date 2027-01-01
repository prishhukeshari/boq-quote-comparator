import sqlite3
from pathlib import Path

def dump_table_counts(db_path: str = "price_history.db") -> dict:
    p = Path(db_path)
    if not p.exists():
        return {"exists": False, "tables": {}}
    conn = sqlite3.connect(str(p))
    try:
        cur = conn.cursor()
        tables = [r[0] for r in cur.execute("SELECT name FROM sqlite_master WHERE type='table'").fetchall()]
        counts = {}
        for t in tables:
            counts[t] = int(cur.execute(f"SELECT COUNT(*) FROM [{t}]").fetchone()[0])
        return {"exists": True, "tables": counts}
    finally:
        conn.close()
