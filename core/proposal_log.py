def build_proposal_entry(company: str, email: str, quote_total: float, currency: str = "KWD", sender: str = "Priyansh") -> dict:
    return {
        "company": str(company).strip(),
        "email": str(email).strip().lower(),
        "quote_total": round(float(quote_total), 3),
        "currency": str(currency).strip().upper(),
        "sender": sender,
        "stage": "Proposal_Sent",
    }
