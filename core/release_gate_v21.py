def check_phase_gate(phase_reached: int, suites_green: bool, sender: str = "Priyansh") -> dict:
    return {
        "phase_reached": int(phase_reached),
        "suites_green": bool(suites_green),
        "sender": sender,
        "ready": int(phase_reached) >= 2185 and bool(suites_green),
    }
