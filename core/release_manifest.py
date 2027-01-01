import json
from datetime import datetime, timezone
from pathlib import Path

def write_release_manifest(version: str = "v2.41", out_path: str = "exports/release_manifest.json") -> Path:
    core_files = sorted(p.name for p in Path("core").glob("*.py")) if Path("core").exists() else []
    test_files = sorted(p.name for p in Path("tests").glob("*.py")) if Path("tests").exists() else []
    payload = {
        "version": version,
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "core_modules": core_files,
        "test_suites": test_files,
        "module_count": len(core_files),
    }
    dest = Path(out_path)
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    return dest
