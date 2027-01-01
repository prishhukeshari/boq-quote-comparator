def estimate_sea_freight(weight_kg: float, rate_per_ton_usd: float = 85.0, fuel_surcharge_pct: float = 12.0) -> dict:
    tons = max(0.0, float(weight_kg)) / 1000.0
    base = tons * float(rate_per_ton_usd)
    surcharge = base * (float(fuel_surcharge_pct) / 100.0)
    return {"tons": round(tons, 4), "base_freight_usd": round(base, 2), "surcharge_usd": round(surcharge, 2), "total_freight_usd": round(base + surcharge, 2)}
