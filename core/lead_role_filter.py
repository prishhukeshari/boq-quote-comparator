import pandas as pd

BUYER_ROLES = ("procurement", "tender", "bid", "estim", "qs", "commercial", "purchas", "supply")

def filter_buyer_leads(df: pd.DataFrame, role_col: str = "Role_Hint") -> pd.DataFrame:
    if df is None or df.empty:
        return pd.DataFrame()
    col = role_col if role_col in df.columns else df.columns[0]
    mask = df[col].astype(str).str.lower().apply(lambda s: any(k in s for k in BUYER_ROLES))
    return df[mask].reset_index(drop=True)
