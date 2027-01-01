def is_due_soon(days_to_due: int, warn_days: int = 7) -> bool:
    return 0 <= int(days_to_due) <= int(warn_days)
