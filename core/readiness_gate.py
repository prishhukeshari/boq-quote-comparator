def evaluate_release_gate(tests_passed: bool, open_critical_bugs: int, db_ready: bool) -> dict:
    blocked_by = []
    if not tests_passed: blocked_by.append("TESTS_FAILED")
    if int(open_critical_bugs) > 0: blocked_by.append("CRITICAL_BUGS")
    if not db_ready: blocked_by.append("DB_NOT_READY")
    return {"go_live": len(blocked_by) == 0, "blockers": blocked_by}
