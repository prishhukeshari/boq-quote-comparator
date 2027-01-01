from pathlib import Path

def write_summary_text(tender_id: str, lines: list[str], out_path: str = "exports/summary.txt") -> Path:
    dest = Path(out_path)
    dest.parent.mkdir(parents=True, exist_ok=True)
    header = f"TENDER SUMMARY: {tender_id}"
    body = "\n".join(f"- {ln}" for ln in (lines or []))
    dest.write_text(f"{header}\n{body}\n", encoding="utf-8")
    return dest
