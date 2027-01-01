import pandas as pd
from core.audit_hash_chain import compute_record_hash
from core.bond_expiry_guard import check_bond_validity
from core.bounce_rate_guard import evaluate_bounce_rate
from core.boq_missing_specs import find_missing_spec_rows
from core.cadence_checker import validate_send_interval
from core.executive_digest_pack import render_portfolio_digest
from core.fx_lock_check import check_fx_lock
from core.invoice_line_audit import audit_invoice_lines
from core.item_rate_variance import compute_item_spreads
from core.lead_role_filter import filter_buyer_leads
from core.retention_release_log import build_release_milestones
from core.rfq_sla_summary import summarize_rfq_sla
from core.subcontractor_kyc import validate_subcontractor_doc
from core.supplier_tier_matrix import assign_supplier_tiers
from core.tender_priority import rank_tender_priority
from core.webhook_payload import build_erp_webhook

def run_v13_checks() -> dict:
    quotes = pd.DataFrame([{"item_id": "1", "supplier": "A", "unit_rate": 10.0}, {"item_id": "1", "supplier": "B", "unit_rate": 14.0}])
    inv = audit_invoice_lines(pd.DataFrame([{"line_id": "L1", "expected": 100.0, "billed": 100.0}]))
    tiers = assign_supplier_tiers(pd.DataFrame([{"supplier": "A", "score": 90.0}]))
    leads = filter_buyer_leads(pd.DataFrame([{"Role_Hint": "Procurement Manager"}]))
    return {
        "bond": check_bond_validity(45),
        "kyc": validate_subcontractor_doc(True, True, True),
        "spread_rows": int(len(compute_item_spreads(quotes))),
        "bounce": evaluate_bounce_rate(100, 2),
        "cadence": validate_send_interval(180, 120, 7),
        "inv_mismatches": int(inv["mismatch"].sum()),
        "webhook_event": build_erp_webhook("PO_CREATED", "T-615", {})["event"],
        "digest": render_portfolio_digest(3, 50000, 2500, "KWD"),
        "top_tier": str(tiers.loc[0, "tier"]),
        "missing_specs": int(len(find_missing_spec_rows(pd.DataFrame([{"description": "MV Cable 11kV IEC"}])))),
        "fx_lock": check_fx_lock(3.25, 3.26),
        "milestones": len(build_release_milestones(10000)),
        "buyer_leads": int(len(leads)),
        "priority": rank_tender_priority(300000, 4),
        "sla": summarize_rfq_sla(10, 9),
        "hash_len": len(compute_record_hash("GENESIS", "T-615")),
    }
