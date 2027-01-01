from pathlib import Path
import pandas as pd

def merge_and_dedupe_leads(paths: list[str], output_path: str = "master_leads.csv") -> pd.DataFrame:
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
