import pandas as pd
from core.bond_tenor_guard import check_bond_tenor
from core.boq_item_count import count_unique_boq_items
from core.boq_null_rates import count_missing_rates
from core.crm_sla_log import build_sla_record
from core.fx_netting import compute_net_exposure
from core.fx_volatility_tag import tag_volatility
from core.invoice_discount_calc import compute_early_pay_discount
from core.iso_45001_check import check_iso_45001
from core.outreach_daily_quota import remaining_quota
from core.outreach_timezone_v27 import gulf_open_hour
from core.quote_rank_delta import compute_rank_gap
from core.rate_mad_audit import flag_mad_outliers
from core.tender_bid_quorum import has_bid_quorum
from core.tender_scope_lock import can_lock_scope
from core.variation_cap import evaluate_variation_order
from core.vendor_tier_filter import filter_vendors_by_tier

def run_v27_checks() -> dict:
    boq = pd.DataFrame([{"item_code": "A1"}, {"item_code": "A2"}])
    quotes = pd.DataFrame([
        {"item_id": "A1", "supplier": "S1", "unit_rate": 100.0},
        {"item_id": "A1", "supplier": "S2", "unit_rate": 110.0},
    ])
    return {
        "tenor_ok": check_bond_tenor(120, 90)["valid"],
        "vo_ok": evaluate_variation_order(100000, 10000)["within_cap"],
        "mad_rows": int(len(flag_mad_outliers(quotes))),
        "iso_45001": check_iso_45001(["ISO-45001"]),
        "sla_breached": build_sla_record("EPC", 6.0, 12.0)["breached"],
        "net": compute_net_exposure(50000, 20000)["direction"],
        "missing_rates": count_missing_rates(quotes),
        "vendors": len(filter_vendors_by_tier([{"name": "A", "score": 90}, {"name": "B", "score": 50}])),
        "quorum": has_bid_quorum(3, 3),
        "open_hr": gulf_open_hour("OM"),
        "disc": compute_early_pay_discount(1000, 2.0)["net_payable"],
        "items": count_unique_boq_items(boq),
        "gap": compute_rank_gap(100, 125)["gap_pct"],
        "vol": tag_volatility(0.4),
        "lock": can_lock_scope(0, False),
        "quota": remaining_quota(3, 7),
    }
