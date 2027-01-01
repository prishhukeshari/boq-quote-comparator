from __future__ import annotations

import csv
import re
from pathlib import Path
from urllib.parse import urlparse

EMAIL_RE = re.compile(r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$")
BLOCKED_DOMAINS = {"example.com", "test.com", "sentry.io", "wixpress.com"}


def normalize_email(value: str) -> str:
    return (value or "").strip().lower()


def normalize_domain(value: str) -> str:
    raw = (value or "").strip().lower()
    if not raw:
        return ""
    if "://" not in raw:
        raw = f"https://{raw}"
    return (urlparse(raw).hostname or "").removeprefix("www.")


def is_valid_email(email: str) -> bool:
    if not EMAIL_RE.match(email):
        return False
    return email.split("@", 1)[1] not in BLOCKED_DOMAINS


def dedupe_rows(rows: list[dict[str, str]]) -> list[dict[str, str]]:
    seen_emails: set[str] = set()
    seen_keys: set[tuple[str, str]] = set()
    seen_queries: set[tuple[str, str]] = set()
    cleaned: list[dict[str, str]] = []

    for row in rows:
        email = normalize_email(row.get("email", ""))
        domain = normalize_domain(row.get("domain", "")) or (email.split("@", 1)[1] if "@" in email else "")
        company = " ".join((row.get("company", "") or "").split()).strip()
        query = (row.get("search_query", "") or "").strip()
        segment = (row.get("segment", "") or "").strip().lower()

        if email:
            if not is_valid_email(email) or email in seen_emails:
                continue
            seen_emails.add(email)
        elif company or domain:
            key = (company.lower(), domain)
            if key in seen_keys:
                continue
            seen_keys.add(key)
        elif query:
            q_key = (segment, query.lower())
            if q_key in seen_queries:
                continue
            seen_queries.add(q_key)
        else:
            continue

        updated = dict(row)
        updated["email"] = email
        updated["domain"] = domain
        updated["company"] = company
        cleaned.append(updated)

    return cleaned


def dedupe_csv(input_path: str | Path, output_path: str | Path) -> int:
    src = Path(input_path)
    dst = Path(output_path)
    if not src.exists():
        raise FileNotFoundError(f"Input CSV not found: {src}")

    with src.open("r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        fieldnames = list(reader.fieldnames or ["company", "domain", "email", "segment", "city", "source"])
        rows = list(reader)

    deduped = dedupe_rows(rows)
    for col in ("company", "domain", "email"):
        if col not in fieldnames:
            fieldnames.append(col)

    dst.parent.mkdir(parents=True, exist_ok=True)
    with dst.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(deduped)

    return len(deduped)


def merge_and_dedupe_leads(paths: list[str], output_path: str = "master_leads.csv"):
    """Merge multiple lead CSVs and deduplicate by normalized email."""
    import pandas as pd

    frames = []
    for p in paths:
        fp = Path(p)
        if fp.exists() and fp.stat().st_size > 0:
            df = pd.read_csv(fp)
            df["_source_file"] = fp.name
            frames.append(df)
    if not frames:
        return pd.DataFrame(columns=["Email", "Company_Name", "Outreach_Stage", "Last_Sent_Date"])
    merged = pd.concat(frames, ignore_index=True)
    email_col = "Email" if "Email" in merged.columns else merged.columns[0]
    merged[email_col] = merged[email_col].astype(str).str.strip().str.lower()
    merged = merged[merged[email_col].str.contains("@", na=False)]
    merged = merged.drop_duplicates(subset=[email_col], keep="first").reset_index(drop=True)
    dest = Path(output_path)
    dest.parent.mkdir(parents=True, exist_ok=True)
    tmp = dest.with_suffix(dest.suffix + ".tmp")
    merged.to_csv(tmp, index=False)
    tmp.replace(dest)
    return merged


if __name__ == "__main__":
    sample = Path("data/kuwait_tier2_candidates.csv")
    if sample.exists():
        print(f"Deduped rows: {dedupe_csv(sample, Path('data/kuwait_tier2_deduped.csv'))}")
