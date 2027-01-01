def render_executive_brief(tender_id: str, currency: str, kpis: dict, compliance_issues: int = 0) -> str:
    return (
        f"# Executive Brief ? {tender_id}\n\n"
        f"- **Total Quoted:** {kpis.get('total_quoted', 0)} {currency}\n"
        f"- **Lowest Eligible Supplier:** {kpis.get('lowest_eligible_supplier', 'N/A')}\n"
        f"- **Best Value Supplier:** {kpis.get('best_value_supplier', 'N/A')}\n"
        f"- **Split-Order Savings:** {kpis.get('split_savings', 0)} {currency}\n"
        f"- **Compliance Flags:** {compliance_issues}\n"
    )
