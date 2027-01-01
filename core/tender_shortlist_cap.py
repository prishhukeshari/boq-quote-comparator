def trim_shortlist(suppliers: list[str], max_count: int = 4) -> list[str]:
    return list(suppliers or [])[:max(0, int(max_count))]
