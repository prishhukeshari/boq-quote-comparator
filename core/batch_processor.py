from pathlib import Path
import pandas as pd
from core.doc_intelligence import extract_document_items

def scan_tender_folder(folder_path: str | Path = "data/incoming_quotes") -> pd.DataFrame:
    root = Path(folder_path)
    if not root.exists():
        return pd.DataFrame()
    frames = []
    for p in sorted(root.iterdir()):
        if p.suffix.lower() in {".csv", ".xlsx", ".xls", ".pdf"}:
            df, meta = extract_document_items(p)
            if not df.empty:
                df["_file"] = meta["source_file"]
                frames.append(df)
    return pd.concat(frames, ignore_index=True) if frames else pd.DataFrame()
