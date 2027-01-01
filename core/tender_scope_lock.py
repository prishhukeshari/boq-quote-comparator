def can_lock_scope(open_rfis: int, addendum_pending: bool) -> bool:
    return int(open_rfis) == 0 and not bool(addendum_pending)
