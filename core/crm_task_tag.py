def build_crm_followup_tag(company: str, priority: str = "HIGH", sender: str = "Priyansh") -> dict:
    return {
        "company": str(company).strip(),
        "priority": str(priority).strip().upper(),
        "owner": sender,
        "tag": f"BOQ_{str(priority).strip().upper()}",
    }
