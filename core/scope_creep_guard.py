def detect_scope_creep(original_lines: int, current_lines: int, max_growth_pct: float = 15.0) -> dict:
    orig = max(1, int(original_lines))
    curr = max(0, int(current_lines))
    growth_pct = round(((curr - orig) / orig) * 100.0, 2)
    return {"original": orig, "current": curr, "growth_pct": growth_pct, "alert": growth_pct > float(max_growth_pct)}
