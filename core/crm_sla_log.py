def build_sla_record(company: str, response_hours: float, target_hours: float = 12.0, sender: str = "Priyansh") -> dict:
    rh = float(response_hours)
    th = float(target_hours)
    return {
        "company": str(company).strip(),
        "response_hours": rh,
        "target_hours": th,
        "breached": rh > th,
        "owner": sender,
    }
