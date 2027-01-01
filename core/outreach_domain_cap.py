def allow_domain_send(domain: str, sent_to_domain: int, per_domain_cap: int = 2) -> bool:
    if not str(domain or "").strip():
        return False
    return int(sent_to_domain) < int(per_domain_cap)
