def build_award_notice(tender_id: str, supplier: str, award_amount: float, currency: str = "KWD", sender: str = "Priyansh") -> str:
    return (
        f"Subject: Letter of Intent / Award Notice ? {tender_id}\n\n"
        f"Dear {supplier},\n\n"
        f"Subject to final contract execution and performance bond submission, you are provisionally selected "
        f"for {tender_id} at {round(float(award_amount), 3)} {currency}.\n\n"
        f"Regards,\n{sender}"
    )
