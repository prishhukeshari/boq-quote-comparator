import re
import pandas as pd

EMAIL_RE = re.compile(r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$")

def sanitize_lead_table(df: pd.DataFrame) -> tuple[pd.DataFrame, dict]:
    if df is None or df.empty:
        return pd.DataFrame(), {"input_rows": 0, "valid_rows": 0, "dropped_rows": 0}
    work = df.copy()
    email_col = "Email" if "Email" in work.columns else work.columns[0]
    work[email_col] = work[email_col].astype(str).str.strip().str.lower()
    valid_mask = work[email_col].apply(lambda e: bool(EMAIL_RE.match(e)))
    clean = work[valid_mask].drop_duplicates(subset=[email_col], keep="first").reset_index(drop=True)
    return clean, {"input_rows": int(len(work)), "valid_rows": int(len(clean)), "dropped_rows": int(len(work) - len(clean))}
