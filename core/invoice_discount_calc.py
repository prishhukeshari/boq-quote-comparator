def compute_early_pay_discount(amount: float, discount_pct: float = 2.0) -> dict:
    amt = float(amount)
    disc = round(amt * (float(discount_pct) / 100.0), 3)
    return {"amount": amt, "discount": disc, "net_payable": round(amt - disc, 3)}
