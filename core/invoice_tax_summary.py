def summarize_tax_totals(rows: list[tuple[float, float]]) -> dict:
    net = sum(float(n) for n, _ in (rows or []))
    tax = sum(float(t) for _, t in (rows or []))
    return {"net": round(net, 3), "tax": round(tax, 3), "gross": round(net + tax, 3)}
