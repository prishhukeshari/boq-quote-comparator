import pandas as pd

def compute_concentration_risk(award_df: pd.DataFrame, amount_col: str = "amount") -> dict:
    if award_df is None or award_df.empty:
        return {"top_supplier": None, "top_share_pct": 0.0, "high_concentration": False}
    grp = award_df.groupby("supplier")[amount_col].sum()
    total = float(grp.sum())
    if total <= 0:
        return {"top_supplier": None, "top_share_pct": 0.0, "high_concentration": False}
    top_sup = str(grp.idxmax())
    share = round((float(grp.max()) / total) * 100.0, 2)
    return {"top_supplier": top_sup, "top_share_pct": share, "high_concentration": share >= 60.0}
