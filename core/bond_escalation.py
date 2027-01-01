def flag_bond_escalation(days_remaining: int, contract_value: float) -> dict:
    rem = int(days_remaining)
    val = float(contract_value)
    urgent = rem <= 15 and val >= 50000
    return {"days_remaining": rem, "contract_value": val, "escalate": urgent}
