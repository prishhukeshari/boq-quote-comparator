def render_portfolio_digest(tenders: int, total_quoted: float, total_savings: float, currency: str = "KWD") -> str:
    return (
        f"Portfolio Digest ({currency}): {int(tenders)} tenders | "
        f"Quoted={round(float(total_quoted), 2)} | Savings={round(float(total_savings), 3)}"
    )
