def resolve_approval_authority(tender_value_usd: float) -> dict:
    val = float(tender_value_usd)
    if val >= 1000000:
        return {"level": "EXEC_BOARD", "approvers": ["Procurement Lead", "Commercial Director", "CFO", "CEO"]}
    if val >= 250000:
        return {"level": "SENIOR_MGMT", "approvers": ["Procurement Lead", "Commercial Director", "CFO"]}
    if val >= 50000:
        return {"level": "DEPT_HEAD", "approvers": ["Procurement Lead", "Manager"]}
    return {"level": "STANDARD", "approvers": ["Procurement Lead"]}
