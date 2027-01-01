import pandas as pd

GCC_TLDS = {".kw": "Kuwait", ".om": "Oman", ".bh": "Bahrain", ".sa": "Saudi_Arabia", ".ae": "UAE", ".qa": "Qatar"}

def tag_gcc_market(df: pd.DataFrame) -> pd.DataFrame:
    if df is None or df.empty:
        return pd.DataFrame()
    out = df.copy()
    email_col = "Email" if "Email" in out.columns else out.columns[0]
    markets = []
    for em in out[email_col].astype(str).str.lower():
        domain = em.split("@")[-1] if "@" in em else ""
        hit = next((v for k, v in GCC_TLDS.items() if domain.endswith(k)), "GCC_Other")
        markets.append(hit)
    out["Market"] = markets
    return out
