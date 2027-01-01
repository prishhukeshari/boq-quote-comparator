def render_readiness_markdown(tender_id: str, readiness_score: int, blockers: list[str]) -> str:
    blk = ", ".join(blockers) if blockers else "None"
    return f"### Readiness Report ? {tender_id}\n- Score: {int(readiness_score)}/100\n- Blockers: {blk}"
