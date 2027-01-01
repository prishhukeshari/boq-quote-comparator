def calc_retention_tranche(total_retention: float, release_pct: float = 50.0) -> float:
    return round(float(total_retention) * (float(release_pct) / 100.0), 3)
