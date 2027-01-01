from pathlib import Path
import zipfile

def create_exports_zip(export_dir: str = "exports", zip_path: str = "exports/tender_bundle.zip") -> Path:
    src_dir = Path(export_dir)
    dest = Path(zip_path)
    dest.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(dest, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        if src_dir.exists():
            for p in sorted(src_dir.rglob("*")):
                if p.is_file() and p.resolve() != dest.resolve():
                    zf.write(p, arcname=str(p.relative_to(src_dir)))
    return dest
