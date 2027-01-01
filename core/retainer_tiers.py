def recommend_retainer_tier(monthly_tenders: int, avg_boq_usd: float) -> dict:
    if monthly_tenders >= 12 or avg_boq_usd >= 500000:
        return {"tier": "ENTERPRISE_DESK", "monthly_usd": 2000, "sla_hours": 12}
    if monthly_tenders >= 5 or avg_boq_usd >= 150000:
        return {"tier": "GROWTH_EPC", "monthly_usd": 1500, "sla_hours": 24}
    return {"tier": "STARTER_PILOT", "monthly_usd": 1000, "sla_hours": 48}
