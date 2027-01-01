import sqlite3
from pathlib import Path

def get_db_page_stats(db_path: str = "price_history.db") -> dict:
    p = Path(db_path)
    if not p.exists():
        return {"exists": False, "page_size": 0, "page_count": 0}
    conn = sqlite3.connect(str(p))
    try:
        ps = int(conn.execute("PRAGMA page_size;").fetchone()[0])
        pc = int(conn.execute("PRAGMA page_count;").fetchone()[0])
        return {"exists": True, "page_size": ps, "page_count": pc}
    finally:
        conn.close()
