def project_monthly_cashflow(monthly_retainers_usd: list[float], monthly_costs_usd: float = 45.0) -> dict:
    rev = round(sum(float(x) for x in (monthly_retainers_usd or [])), 2)
    cost = round(float(monthly_costs_usd), 2)
    net = round(rev - cost, 2)
    return {"gross_revenue_usd": rev, "operating_cost_usd": cost, "net_cashflow_usd": net}
