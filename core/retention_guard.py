def evaluate_retention_release(dlp_complete: bool, defects_open: int, final_cert_signed: bool) -> dict:
    blockers = []
    if not dlp_complete: blockers.append("DLP_INCOMPLETE")
    if int(defects_open) > 0: blockers.append("OPEN_DEFECTS")
    if not final_cert_signed: blockers.append("NO_FINAL_CERT")
    return {"can_release": len(blockers) == 0, "blockers": blockers}
