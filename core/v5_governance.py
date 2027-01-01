import pandas as pd
from core.budget_variance import compute_budget_variance
from core.duplicate_item_guard import find_duplicate_boq_items
from core.erp_dynamics_adapter import to_dynamics_po_payload
from core.erp_oracle_adapter import to_oracle_fusion_payload
from core.erp_sap_adapter import to_sap_po_payload
from core.erp_tally_adapter import to_tally_xml_stub
from core.escalation_matrix import resolve_approval_authority
from core.icv_local_content import score_local_content
from core.incoterms_adjuster import normalize_incoterm_price
from core.lc_cost_estimator import estimate_lc_fees
from core.phase_registry import write_phase_registry
from core.retention_calculator import compute_retention_schedule
from core.supplier_diversity import compute_concentration_risk
from core.vat_tax_splitter import split_vat

def run_v5_governance(tender_id: str, supplier: str, currency: str, order_value: float, boq_df: pd.DataFrame, items_df: pd.DataFrame) -> dict:
    return {
        "approval": resolve_approval_authority(order_value),
        "lc_fees": estimate_lc_fees(order_value),
        "retention": compute_retention_schedule(order_value),
        "vat": split_vat(order_value, 5.0),
        "ddp": normalize_incoterm_price(order_value, "FOB"),
        "duplicates": int(len(find_duplicate_boq_items(boq_df))),
        "erp_sap": to_sap_po_payload(tender_id, supplier, currency, items_df),
        "erp_oracle": to_oracle_fusion_payload(tender_id, supplier, currency, items_df),
        "erp_dynamics": to_dynamics_po_payload(tender_id, supplier, currency, items_df),
        "erp_tally_len": len(to_tally_xml_stub(tender_id, supplier, order_value, currency)),
        "registry": str(write_phase_registry(165)),
    }
