def compute_net_exposure(inflows: float, outflows: float) -> dict:
    inf = float(inflows)
    out = float(outflows)
    net = round(inf - out, 3)
    return {"inflows": inf, "outflows": out, "net_exposure": net, "direction": "LONG" if net >= 0 else "SHORT"}
