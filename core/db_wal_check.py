import sqlite3
from pathlib import Path

def get_journal_mode(db_path: str = "price_history.db") -> str:
    p = Path(db_path)
    if not p.exists():
        return "MISSING"
    conn = sqlite3.connect(str(p))
    try:
        row = conn.execute("PRAGMA journal_mode;").fetchone()
        return str(row[0]).upper() if row else "UNKNOWN"
    finally:
        conn.close()
