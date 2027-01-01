import pandas as pd

def build_quote_coverage_matrix(quotes_df: pd.DataFrame) -> pd.DataFrame:
    if quotes_df is None or quotes_df.empty:
        return pd.DataFrame()
    piv = quotes_df.pivot_table(index="item_id", columns="supplier", values="unit_rate" if "unit_rate" in quotes_df.columns else "rate", aggfunc="count", fill_value=0)
    piv["suppliers_quoted"] = (piv > 0).sum(axis=1)
    return piv.reset_index()
