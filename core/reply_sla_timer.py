def evaluate_reply_sla(hours_since_reply: float, target_hours: float = 4.0) -> str:
    return "BREACH" if float(hours_since_reply) > float(target_hours) else "OK"
