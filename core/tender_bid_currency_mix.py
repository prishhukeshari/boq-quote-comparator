import pandas as pd

def summarize_bid_currencies(quotes_df: pd.DataFrame) -> dict[str, int]:
    if quotes_df is None or quotes_df.empty or "currency" not in quotes_df.columns:
        return {}
    vc = quotes_df["currency"].astype(str).str.strip().str.upper().value_counts()
    return {str(k): int(v) for k, v in vc.items()}
