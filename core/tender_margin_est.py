def estimate_gross_margin(revenue: float, direct_cost: float) -> dict:
    rev = float(revenue)
    cost = float(direct_cost)
    gp = round(rev - cost, 3)
    pct = round((gp / rev) * 100.0, 2) if rev else 0.0
    return {"gross_profit": gp, "margin_pct": pct}
