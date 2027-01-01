import pandas as pd
def build_executive_kpis(evaluated_df: pd.DataFrame, split_summary: dict) -> dict:
    if evaluated_df is None or evaluated_df.empty:
        return {"total_quoted":0.0,"lowest_eligible_supplier":"N/A","best_value_supplier":"N/A","split_savings":0.0,"supplier_count":0}
    return {"total_quoted":round(float(evaluated_df["landed_cost"].sum()),2),"lowest_eligible_supplier":str(evaluated_df.sort_values("landed_cost").iloc[0]["supplier"]),"best_value_supplier":str(evaluated_df.sort_values("best_value_rank").iloc[0]["supplier"]),"split_savings":float(split_summary.get("estimated_savings",0.0)),"supplier_count":int(evaluated_df["supplier"].nunique())}
def build_supplier_scorecard(history_df: pd.DataFrame) -> pd.DataFrame:
    if history_df is None or history_df.empty: return pd.DataFrame(columns=["supplier","quotes_count","avg_rate","min_rate","max_rate"])
    return history_df.groupby("supplier_name", dropna=False)["unit_rate"].agg(quotes_count="count",avg_rate="mean",min_rate="min",max_rate="max").reset_index().rename(columns={"supplier_name":"supplier"}).round(3)
