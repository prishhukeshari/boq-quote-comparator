def score_spec_match(req_spec: str, offered_spec: str) -> float:
    req = {t.strip(".,()").lower() for t in str(req_spec or "").split() if len(t) > 2}
    off = {t.strip(".,()").lower() for t in str(offered_spec or "").split() if len(t) > 2}
    if not req:
        return 1.0
    return round(len(req & off) / len(req), 3)
