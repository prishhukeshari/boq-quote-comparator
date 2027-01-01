def score_pilot_readiness(core_modules: int, test_suites: int, has_db: bool, has_workflow: bool) -> dict:
    score = 0
    score += min(40, int(core_modules))
    score += min(30, int(test_suites) * 2)
    score += 15 if has_db else 0
    score += 15 if has_workflow else 0
    score = min(100, score)
    status = "PRODUCTION_READY" if score >= 85 else ("PILOT_READY" if score >= 60 else "IN_PROGRESS")
    return {"score": score, "status": status}
