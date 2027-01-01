PHASES = ("DRAFT", "RFQ_SENT", "LEVELING", "APPROVAL", "AWARDED", "CLOSED")

def normalize_phase(phase: str) -> str:
    p = str(phase or "").strip().upper()
    return p if p in PHASES else "DRAFT"
