def reconcile_bonds(required_bg: float, submitted_bg: float, tol: float = 0.01) -> dict:
    req = float(required_bg)
    sub = float(submitted_bg)
    diff = round(sub - req, 3)
    return {"required": req, "submitted": sub, "diff": diff, "matched": abs(diff) <= float(tol)}
