def compute_compliance_index(tax_ok: bool, hse_ok: bool, bond_ok: bool, icv_ok: bool) -> int:
    score = 0
    for flag, pts in ((tax_ok, 25), (hse_ok, 25), (bond_ok, 25), (icv_ok, 25)):
        if flag:
            score += pts
    return score
