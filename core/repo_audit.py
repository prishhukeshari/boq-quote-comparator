from pathlib import Path

def audit_repo_layout(base_dir: str = ".") -> dict:
    root = Path(base_dir)
    core_files = sorted(p.name for p in (root / "core").glob("*.py")) if (root / "core").exists() else []
    test_files = sorted(p.name for p in (root / "tests").glob("*.py")) if (root / "tests").exists() else []
    apps = sorted(p.name for p in root.glob("app*.py"))
    return {
        "core_count": len(core_files),
        "test_count": len(test_files),
        "apps": apps,
        "has_workflow": (root / ".github/workflows/daily_outreach.yml").exists(),
    }
