import json
from pathlib import Path
from core.artifact_digest import sha256_file

def build_export_index(export_dir: str = "exports", out_path: str = "exports/index.json") -> Path:
    root = Path(export_dir)
    root.mkdir(parents=True, exist_ok=True)
    entries = []
    for p in sorted(root.rglob("*")):
        if p.is_file() and p.name != "index.json":
            entries.append({"file": str(p.relative_to(root)), "bytes": p.stat().st_size, "sha256": sha256_file(p)[:16]})
    dest = Path(out_path)
    dest.write_text(json.dumps({"count": len(entries), "files": entries}, indent=2), encoding="utf-8")
    return dest
