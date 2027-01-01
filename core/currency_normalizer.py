import pandas as pd
from core.currency_fx import convert_currency

def normalize_offers_currency(offers_df: pd.DataFrame, from_ccy: str, to_ccy: str = "USD", price_col: str = "base_price") -> pd.DataFrame:
    if offers_df is None or offers_df.empty:
        return pd.DataFrame()
    df = offers_df.copy()
    vals = pd.to_numeric(df.get(price_col, 0), errors="coerce").fillna(0.0)
    df[f"{price_col}_{to_ccy.lower()}"] = [convert_currency(v, from_ccy, to_ccy) for v in vals]
    return df
