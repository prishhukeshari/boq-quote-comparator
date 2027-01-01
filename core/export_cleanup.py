from pathlib import Path

def list_stale_exports(export_dir: str = "exports", keep_exts: tuple[str, ...] = (".json", ".xlsx", ".zip")) -> list[str]:
    root = Path(export_dir)
    if not root.exists():
        return []
    return sorted(str(p) for p in root.rglob("*") if p.is_file() and p.suffix.lower() not in keep_exts)
