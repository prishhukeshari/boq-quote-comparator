def extract_exclusions(notes_text: str) -> list[str]:
    lines = [ln.strip(" -*?	") for ln in str(notes_text or "").splitlines()]
    keys = ("exclude", "excluded", "not included", "omit", "client scope", "exempt")
    return [ln for ln in lines if ln and any(k in ln.lower() for k in keys)]
