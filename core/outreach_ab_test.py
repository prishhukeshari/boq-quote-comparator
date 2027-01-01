def pick_subject_variant(index: int) -> str:
    variants = [
        "BOQ quote audit & rate benchmark for {company}",
        "Cut EPC tender comparison time by 70% ? {company}",
        "1-tender sample: L1/L2/L3 + commercial flags ({company})",
    ]
    return variants[abs(int(index)) % len(variants)]
