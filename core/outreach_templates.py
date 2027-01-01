def render_cold_pitch(company: str, market: str = "Kuwait", sender: str = "Priyansh", tier_usd: int = 1500) -> str:
    return (
        f"Subject: BOQ & quote audit automation for {company} ({market})\n\n"
        f"Hi {company} Procurement Team,\n\n"
        f"We help {market} EPC/MEP teams cut BOQ comparison, unit/spec checks, and historical rate benchmarking "
        f"from days to minutes with full Excel audit trails (retainer pilots from ${tier_usd:,}/mo).\n\n"
        f"Happy to run a 1-tender sample on an archived BOQ.\n\nBest,\n{sender}"
    )
