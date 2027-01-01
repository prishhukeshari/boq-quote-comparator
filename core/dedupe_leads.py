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
    Path(output_path).write_text("", encoding="utf-8")
    merged.to_csv(output_path, index=False)
    return merged
