def can_issue_award(bid_count: int, technical_pass: bool, bond_valid: bool) -> bool:
    return int(bid_count) >= 1 and bool(technical_pass) and bool(bond_valid)
