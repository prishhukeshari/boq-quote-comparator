from pathlib import Path
import sqlite3

def run_system_health_check(base_dir: str = ".") -> dict:
    root = Path(base_dir)
    required_files = [
        "core/pipeline_runner.py",
        "core/excel_exporter.py",
        "core/anomaly_detector.py",
        "core/supplier_scorecard.py",
        "core/contract_checker.py",
        "core/quote_normalizer.py",
        "data/price_history.db",
    ]
    missing = [f for f in required_files if not (root / f).exists()]
    db_ok = False
    db_path = root / "data/price_history.db"
    if db_path.exists():
        try:
            with sqlite3.connect(db_path) as conn:
                conn.execute("SELECT 1 FROM item_price_history LIMIT 1")
            db_ok = True
        except Exception:
            db_ok = False
    return {"healthy": (len(missing) == 0 and db_ok), "missing_files": missing, "db_ok": db_ok}
