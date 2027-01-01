def compute_bg_schedule(contract_value: float, advance_pct: float = 10.0, performance_pct: float = 10.0) -> dict:
    val = float(contract_value)
    abg = round(val * (float(advance_pct) / 100.0), 3)
    pbg = round(val * (float(performance_pct) / 100.0), 3)
    return {"advance_bg": abg, "performance_bg": pbg, "total_bg": round(abg + pbg, 3)}
