def build_tender_digest(tender_id: str, currency: str, kpis: dict, risk: dict) -> str:
    return (
        f"[{tender_id}] Total={kpis.get('total_quoted', 0)} {currency} | "
        f"Best={kpis.get('best_value_supplier', 'N/A')} | "
        f"SplitSave={kpis.get('split_savings', 0)} | "
        f"Risk={risk.get('risk_level', 'LOW')} ({risk.get('risk_score', 0)})"
    )
