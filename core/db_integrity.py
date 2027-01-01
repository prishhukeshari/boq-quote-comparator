import sqlite3
from pathlib import Path

def run_sqlite_integrity_check(db_path: str = "price_history.db") -> dict:
    p = Path(db_path)
    if not p.exists():
        return {"exists": False, "ok": False, "result": "MISSING"}
    conn = sqlite3.connect(str(p))
    try:
        res = conn.execute("PRAGMA integrity_check;").fetchone()
        msg = str(res[0]) if res else "UNKNOWN"
        return {"exists": True, "ok": msg.lower() == "ok", "result": msg}
    finally:
        conn.close()
