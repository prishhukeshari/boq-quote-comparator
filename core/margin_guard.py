def check_retainer_margin(retainer_usd: float, monthly_api_cost_usd: float = 0.0, ops_hours: float = 2.0, hourly_ops_cost_usd: float = 15.0) -> dict:
    cost = float(monthly_api_cost_usd) + float(ops_hours) * float(hourly_ops_cost_usd)
    profit = float(retainer_usd) - cost
    margin_pct = round((profit / max(float(retainer_usd), 1e-6)) * 100.0, 2)
    return {"retainer_usd": round(float(retainer_usd), 2), "cost_usd": round(cost, 2), "profit_usd": round(profit, 2), "margin_pct": margin_pct}
