def format_addendum_code(tender_id: str, rev_num: int) -> str:
    return f"{str(tender_id).strip().upper()}-REV{max(0, int(rev_num)):02d}"
