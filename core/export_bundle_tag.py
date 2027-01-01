def build_export_filename(tender_id: str, ext: str = "zip", phase_tag: str = "p1835") -> str:
    clean_id = "".join(c if c.isalnum() or c in ("-", "_") else "_" for c in str(tender_id or "tender"))
    clean_ext = str(ext or "zip").lstrip(".").lower()
    return f"{clean_id}_{phase_tag}.{clean_ext}"
