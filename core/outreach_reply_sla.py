def is_reply_overdue(hours_elapsed: float, sla_hours: float = 24.0) -> bool:
    return float(hours_elapsed) > float(sla_hours)
