def render_signoff_digest(tender_id: str, approved: bool, approvers: list[str]) -> str:
    state = "APPROVED" if approved else "PENDING"
    who = ", ".join(approvers) if approvers else "None"
    return f"[{state}] {tender_id} | Approvers: {who}"
