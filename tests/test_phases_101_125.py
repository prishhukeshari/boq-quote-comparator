from core.client_onboarding_pack import build_onboarding_checklist
from core.portfolio_summary import summarize_tender_index
from core.repo_audit import audit_repo_layout
from core.savings_summary import summarize_savings_ledger
from core.v4_suite import run_v4_diagnostics

def test_phases_101_to_125(tmp_path):
    p_idx = tmp_path / "idx.json"
    p_idx.write_text('[{"tender_id":"T1","currency":"KWD","total_quoted":500}]', encoding="utf-8")
    assert summarize_tender_index(p_idx)["tenders"] == 1
    p_sav = tmp_path / "sav.json"
    p_sav.write_text('[{"tender_id":"T1","total_savings":25.5}]', encoding="utf-8")
    assert summarize_savings_ledger(p_sav)["total_savings"] == 25.5
    steps = build_onboarding_checklist("Gulf EPC", "KWD", "Priyansh")
    assert any("Priyansh" in s for s in steps)
    layout = audit_repo_layout(".")
    assert layout["core_count"] >= 35
    diag = run_v4_diagnostics()
    assert "repo" in diag
