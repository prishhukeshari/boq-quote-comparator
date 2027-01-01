from pathlib import Path
import pandas as pd, pdfplumber
def extract_document_items(file_path: str | Path) -> tuple[pd.DataFrame, dict]:
    path = Path(file_path); ext = path.suffix.lower(); meta = {"source_file":path.name,"parser":ext,"confidence":0.95}
    if ext in {".xlsx",".xls"}: df = pd.read_excel(path); meta["confidence"] = 0.94
    elif ext == ".csv": df = pd.read_csv(path); meta["confidence"] = 0.92
    elif ext == ".pdf":
        tables = []
        with pdfplumber.open(path) as pdf:
            for p_no, page in enumerate(pdf.pages, start=1):
                for tbl in page.extract_tables() or []:
                    if len(tbl) > 1:
                        tdf = pd.DataFrame(tbl[1:], columns=[str(c or f"col_{i}").strip() for i,c in enumerate(tbl[0])])
                        tdf["_page"] = p_no; tables.append(tdf)
        df = pd.concat(tables, ignore_index=True) if tables else pd.DataFrame(); meta["confidence"] = 0.72 if not df.empty else 0.25
    else: raise ValueError(f"Unsupported format: {ext}")
    if not df.empty:
        df = df.dropna(how="all").drop_duplicates().reset_index(drop=True)
        df["_source_ref"] = [f"{path.name}#row{i+1}" for i in range(len(df))]; df["_confidence"] = meta["confidence"]
    return df, meta
