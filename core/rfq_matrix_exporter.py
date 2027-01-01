from pathlib import Path
import pandas as pd
from core.tender_comparator import build_matrix_comparison

def export_rfq_matrix(quotes_df: pd.DataFrame, out_path: str = "exports/rfq_matrix.csv") -> Path:
    dest = Path(out_path)
    dest.parent.mkdir(parents=True, exist_ok=True)
    matrix = build_matrix_comparison(quotes_df)
    matrix.to_csv(dest, index=False)
    return dest
