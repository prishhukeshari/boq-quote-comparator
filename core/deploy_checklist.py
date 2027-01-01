def check_deployment_readiness(tests_ok: bool, secrets_set: bool, app_entry_exists: bool) -> dict:
    missing = []
    if not tests_ok: missing.append("TESTS")
    if not secrets_set: missing.append("SECRETS")
    if not app_entry_exists: missing.append("APP_ENTRY")
    return {"deployable": len(missing) == 0, "missing": missing}
