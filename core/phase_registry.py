import json
from pathlib import Path

def write_phase_registry(max_phase: int = 165, out_path: str = "exports/phase_registry.json") -> Path:
    core_files = sorted(p.name for p in Path("core").glob("*.py")) if Path("core").exists() else []
    test_files = sorted(p.name for p in Path("tests").glob("*.py")) if Path("tests").exists() else []
    dest = Path(out_path)
    dest.parent.mkdir(parents=True, exist_ok=True)
    payload = {"max_phase": int(max_phase), "core_module_count": len(core_files), "test_file_count": len(test_files), "core_modules": core_files, "tests": test_files}
    dest.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    return dest
