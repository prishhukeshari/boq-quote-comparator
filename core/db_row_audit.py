import sqlite3
from pathlib import Path

def sum_sqlite_rows(db_path: str = "price_history.db") -> int:
    p = Path(db_path)
    if not p.exists():
        return 0
    conn = sqlite3.connect(str(p))
    try:
        tables = [r[0] for r in conn.execute("SELECT name FROM sqlite_master WHERE type='table';").fetchall()]
        return sum(int(conn.execute(f"SELECT COUNT(*) FROM [{t}];").fetchone()[0]) for t in tables)
    finally:
        conn.close()
