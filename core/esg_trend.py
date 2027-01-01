def compute_esg_delta(prev_score: float, curr_score: float) -> dict:
    p = float(prev_score)
    c = float(curr_score)
    delta = round(c - p, 2)
    return {"prev": p, "curr": c, "delta": delta, "improved": delta >= 0.0}
