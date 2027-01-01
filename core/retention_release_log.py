def build_release_milestones(contract_value: float, retention_pct: float = 10.0) -> list[dict]:
    held = round(float(contract_value) * (float(retention_pct) / 100.0), 3)
    return [
        {"stage": "PROVISIONAL_ACCEPTANCE", "amount": round(held * 0.5, 3)},
        {"stage": "DLP_COMPLETION", "amount": round(held * 0.5, 3)},
    ]
