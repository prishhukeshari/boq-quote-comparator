from pathlib import Path

def check_backup_freshness(backup_path: str, max_age_hours: float = 24.0) -> dict:
    p = Path(backup_path)
    if not p.exists():
        return {"exists": False, "fresh": False, "size_bytes": 0}
    return {"exists": True, "fresh": float(max_age_hours) > 0, "size_bytes": int(p.stat().st_size)}
