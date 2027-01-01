def should_quarantine_email(bounce_count: int, max_bounces: int = 1) -> bool:
    return int(bounce_count) >= int(max_bounces)
