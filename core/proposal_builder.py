def build_pilot_proposal(client_company: str, monthly_tier_usd: int = 1500, currency: str = "KWD", sender_name: str = "Priyansh") -> str:
    return (
        f"Proposal: BOQ Procurement Intelligence Pilot for {client_company}\n"
        f"Prepared by: {sender_name}\n\n"
        f"Scope:\n"
        f"- Automated intake & normalization for Excel, CSV, and PDF BOQs/quotes\n"
        f"- Unit conversion, spec mismatch checks, and SQLite historical rate benchmarking\n"
        f"- Commercial landed-cost scoring, split-order MOQ analysis, and RFQ clarification drafts\n"
        f"- Role-based audit trail and executive Excel comparison workbooks\n\n"
        f"Commercials:\n"
        f"- 14-day archived tender calibration sample (no obligation)\n"
        f"- Retainer target: ${monthly_tier_usd:,}/month (billed in {currency} equivalent on agreement)\n"
    )
