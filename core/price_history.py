import sqlite3
from pathlib import Path
import pandas as pd
DB_PATH = Path("data/price_history.db")
class PriceHistoryEngine:
    def __init__(self, db_path: Path = DB_PATH):
        self.db_path = Path(db_path); self.db_path.parent.mkdir(parents=True, exist_ok=True); self._init_db()
    def _connect(self): return sqlite3.connect(self.db_path)
    def _init_db(self):
        with self._connect() as conn:
            conn.execute("CREATE TABLE IF NOT EXISTS item_price_history (id INTEGER PRIMARY KEY AUTOINCREMENT, item_code TEXT, item_description TEXT NOT NULL, unit TEXT, supplier_name TEXT, unit_rate REAL NOT NULL, currency TEXT DEFAULT 'KWD', project_name TEXT, recorded_date TEXT DEFAULT (date('now')))")
    def record_quotes(self, df: pd.DataFrame, currency: str = "KWD", project_name: str = "Tender") -> int:
        if df is None or df.empty: return 0
        rows = []
        for _, r in df.iterrows():
            rate = r.get("unit_rate", r.get("rate", None)); desc = str(r.get("description", r.get("item_description", ""))).strip()
            if not desc or rate is None or pd.isna(rate): continue
            rows.append((str(r.get("item_code","")).strip(), desc, str(r.get("unit","")).strip().upper(), str(r.get("supplier", r.get("supplier_name",""))).strip(), float(rate), currency, project_name))
        if not rows: return 0
        with self._connect() as conn:
            conn.executemany("INSERT INTO item_price_history (item_code,item_description,unit,supplier_name,unit_rate,currency,project_name) VALUES (?,?,?,?,?,?,?)", rows)
        return len(rows)
    def benchmark_rate(self, description: str, current_rate: float) -> dict:
        with self._connect() as conn:
            df = pd.read_sql_query("SELECT unit_rate, supplier_name FROM item_price_history", conn)
        if df.empty: return {"status":"NO_HISTORY","avg_rate":None,"delta_pct":None}
        avg_rate = float(df["unit_rate"].mean())
        if avg_rate <= 0: return {"status":"INVALID_BASE","avg_rate":None,"delta_pct":None}
        delta_pct = round(((current_rate - avg_rate) / avg_rate) * 100, 2)
        flag = "SPIKE" if delta_pct > 15 else ("LOW_ANOMALY" if delta_pct < -20 else "NORMAL")
        return {"status":flag,"avg_rate":round(avg_rate,3),"delta_pct":delta_pct}
