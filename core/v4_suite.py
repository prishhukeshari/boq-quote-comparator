from core.client_onboarding_pack import build_onboarding_checklist
from core.portfolio_summary import summarize_tender_index
from core.repo_audit import audit_repo_layout
from core.savings_summary import summarize_savings_ledger

def run_v4_diagnostics(client_name: str = "Kuwait EPC Client", currency: str = "KWD", sender_name: str = "Priyansh") -> dict:
    return {
        "repo": audit_repo_layout("."),
        "portfolio": summarize_tender_index(),
        "savings": summarize_savings_ledger(),
        "onboarding": build_onboarding_checklist(client_name, currency, sender_name),
    }
