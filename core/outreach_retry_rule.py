def should_retry_send(attempt: int, max_attempts: int = 3, is_hard_bounce: bool = False) -> bool:
    if is_hard_bounce:
        return False
    return 1 <= int(attempt) < int(max_attempts)
