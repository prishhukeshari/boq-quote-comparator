import pandas as pd

def count_bids_per_item(quotes_df: pd.DataFrame) -> dict[str, int]:
    if quotes_df is None or quotes_df.empty or "item_id" not in quotes_df.columns:
        return {}
    vc = quotes_df["item_id"].astype(str).str.strip().value_counts()
    return {str(k): int(v) for k, v in vc.items()}
