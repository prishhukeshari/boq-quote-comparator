def check_bond_currency(bond_ccy: str, tender_ccy: str) -> bool:
    return str(bond_ccy or "").strip().upper() == str(tender_ccy or "").strip().upper()
