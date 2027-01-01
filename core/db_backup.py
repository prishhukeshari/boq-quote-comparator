import shutil
from datetime import datetime, timezone
from pathlib import Path

def backup_sqlite_db(db_path: str = "data/price_history.db", backup_dir: str = "exports/backups") -> Path | None:
    src = Path(db_path)
    if not src.exists():
        return None
    dest_dir = Path(backup_dir)
    dest_dir.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
    dest = dest_dir / f"price_history_{stamp}.db"
    shutil.copy2(src, dest)
    return dest
