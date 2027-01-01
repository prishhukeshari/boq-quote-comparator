import pandas as pd
from core.bond_tenor_guard import check_bond_tenor
from core.boq_item_count import count_unique_boq_items
from core.boq_null_rates import count_missing_rates
from core.crm_sla_log import build_sla_record
from core.db_pragma_stats import get_db_page_stats
from core.export_manifest_v27 import write_v27_manifest
from core.fx_netting import compute_net_exposure
from core.fx_volatility_tag import tag_volatility
from core.invoice_discount_calc import compute_early_pay_discount
from core.iso_45001_check import check_iso_45001
from core.outreach_daily_quota import remaining_quota
from core.outreach_timezone_v27 import gulf_open_hour
from core.quote_rank_delta import compute_rank_gap
from core.rate_mad_audit import flag_mad_outliers
from core.release_hash_v27 import write_release_checksum
from core.tender_bid_quorum import has_bid_quorum
from core.tender_scope_lock import can_lock_scope
from core.v27_suite import run_v27_checks
from core.variation_cap import evaluate_variation_order
from core.vendor_tier_filter import filter_vendors_by_tier

def test_phases_4986_to_5785(tmp_path):
    assert check_bond_tenor(60, 90)["shortfall_days"] == 30
    assert evaluate_variation_order(1000, 300, 20.0)["within_cap"] is False
    q = pd.DataFrame([
        {"item_id": "1", "supplier": "A", "unit_rate": 10.0},
        {"item_id": "1", "supplier": "B", "unit_rate": 10.0},
        {"item_id": "1", "supplier": "C", "unit_rate": 90.0},
    ])
    assert bool(flag_mad_outliers(q, 1.0).loc[2, "outlier"]) is True
    assert check_iso_45001(["ISO45001"]) is True
    rec = build_sla_record("Gulf EPC", 20.0, 12.0, "Priyansh")
    assert rec["breached"] is True and rec["owner"] == "Priyansh"
    assert compute_net_exposure(100, 250)["net_exposure"] == -150.0
    chk = write_release_checksum(5785, str(tmp_path / "chk.json"))
    assert chk.exists()
    assert get_db_page_stats(str(tmp_path / "no.db"))["exists"] is False
    assert count_missing_rates(pd.DataFrame([{"unit_rate": 0}, {"unit_rate": 5}])) == 1
    assert filter_vendors_by_tier([{"name": "X", "score": 80}]) == ["X"]
    assert has_bid_quorum(2, 3) is False
    assert gulf_open_hour("KW") == 9
    assert compute_early_pay_discount(500, 2.0)["discount"] == 10.0
    assert count_unique_boq_items(pd.DataFrame([{"item_code": "1"}, {"item_code": "1"}])) == 1
    assert compute_rank_gap(200, 220)["gap_abs"] == 20.0
    assert tag_volatility(4.5) == "HIGH"
    assert can_lock_scope(1, False) is False
    assert remaining_quota(7, 7) == 0
    m = write_v27_manifest(5785, str(tmp_path / "v27.json"))
    assert m.exists()
    assert run_v27_checks()["quorum"] is True
