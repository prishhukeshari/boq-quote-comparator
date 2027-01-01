def resolve_sender_name(name: str | None = None) -> str:
    cleaned = str(name or "").strip()
    return cleaned if cleaned else "Priyansh"
