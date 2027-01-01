def build_crm_stage_event(email: str, company: str, stage: str, owner: str = "Priyansh") -> dict:
    return {
        "email": str(email).strip().lower(),
        "company": str(company).strip(),
        "stage": str(stage).strip(),
        "owner": str(owner).strip(),
        "source": "boq_quote_comparator",
    }
