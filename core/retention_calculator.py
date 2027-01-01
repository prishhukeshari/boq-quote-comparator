def compute_retention_schedule(contract_value: float, retention_pct: float = 10.0, dlp_release_pct: float = 50.0) -> dict:
    held = round(float(contract_value) * (float(retention_pct) / 100.0), 3)
    handover_release = round(held * (float(dlp_release_pct) / 100.0), 3)
    final_release = round(held - handover_release, 3)
    return {"contract_value": round(float(contract_value), 3), "retention_held": held, "handover_release": handover_release, "final_dlp_release": final_release}
