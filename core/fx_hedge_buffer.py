def compute_hedge_buffer(amount: float, buffer_pct: float = 2.5) -> dict:
    amt = float(amount)
    buf = round(amt * (float(buffer_pct) / 100.0), 3)
    return {"base_amount": amt, "buffer_amount": buf, "buffered_total": round(amt + buf, 3)}
