def format_kpi_delta(current: float, previous: float, currency: str = "") -> dict:
    curr, prev = float(current), float(previous)
    diff = round(curr - prev, 3)
    pct = round((diff / prev) * 100.0, 2) if prev else 0.0
    suffix = f" {currency}".strip()
    return {"delta_text": f"{diff:+g}{suffix} ({pct:+.1f}%)", "diff": diff, "pct": pct}
