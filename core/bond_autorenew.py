def should_renew_bond(days_left: int, contract_active: bool, threshold_days: int = 30) -> bool:
    return bool(contract_active) and int(days_left) <= int(threshold_days)
