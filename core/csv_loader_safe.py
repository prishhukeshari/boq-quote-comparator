from pathlib import Path
import pandas as pd
from core.quote_normalizer import normalize_quote_columns

def load_normalized_csv(path: str | Path) -> pd.DataFrame:
    p = Path(path)
    if not p.exists() or p.stat().st_size == 0:
        return pd.DataFrame()
    df = pd.read_csv(p)
    return normalize_quote_columns(df)
