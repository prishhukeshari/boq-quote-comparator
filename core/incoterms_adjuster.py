INCOTERM_BUFFERS = {"EXW": 0.12, "FCA": 0.10, "FOB": 0.08, "CFR": 0.04, "CIF": 0.02, "DAP": 0.01, "DDP": 0.0}

def normalize_incoterm_price(price: float, incoterm: str = "DDP") -> dict:
    term = str(incoterm or "DDP").strip().upper()
    buf = INCOTERM_BUFFERS.get(term, 0.0)
    ddp_equiv = round(float(price) * (1.0 + buf), 3)
    return {"incoterm": term, "quoted_price": round(float(price), 3), "buffer_pct": round(buf * 100, 1), "ddp_equivalent": ddp_equiv}
