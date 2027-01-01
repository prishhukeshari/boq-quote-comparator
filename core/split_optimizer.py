import pandas as pd
def optimize_split_order(quotes_df: pd.DataFrame, min_order_value: float = 0.0) -> dict:
    if quotes_df.empty: return {"single_best_supplier":None,"single_cost":0.0,"split_cost":0.0,"estimated_savings":0.0}
    totals = quotes_df.groupby("supplier")["total_line_cost"].sum()
    s_sup = totals.idxmin(); s_cost = float(totals.min())
    best = quotes_df.sort_values("total_line_cost").groupby("item_id").first()
    sp_cost = float(best["total_line_cost"].sum()); sp_sups = best["supplier"].value_counts().to_dict()
    moq_ok = all(totals.get(s, 0.0) >= min_order_value for s in sp_sups)
    eff = sp_cost if moq_ok else s_cost
    return {"single_best_supplier":s_sup,"single_cost":round(s_cost,3),"split_cost":round(eff,3),"estimated_savings":round(max(0.0, s_cost-eff),3),"moq_satisfied":moq_ok,"split_breakdown":sp_sups}
