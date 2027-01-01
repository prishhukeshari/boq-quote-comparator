def estimate_retainer_roi(monthly_tenders: int, avg_boq_value_usd: float, manual_hours_per_tender: float, hourly_cost_usd: float = 35.0, leakage_rate_pct: float = 1.5, retainer_usd: float = 1500.0) -> dict:
    hours_saved = monthly_tenders * manual_hours_per_tender * 0.65
    labor_savings = hours_saved * hourly_cost_usd
    leakage_avoided = monthly_tenders * avg_boq_value_usd * (leakage_rate_pct / 100.0) * 0.40
    total_value = labor_savings + leakage_avoided
    payback_multiple = round(total_value / max(retainer_usd, 1.0), 2)
    return {
        "retainer_usd": round(retainer_usd, 2),
        "hours_saved_monthly": round(hours_saved, 1),
        "labor_savings_usd": round(labor_savings, 2),
        "leakage_avoided_usd": round(leakage_avoided, 2),
        "total_estimated_value_usd": round(total_value, 2),
        "roi_multiple": payback_multiple,
    }
