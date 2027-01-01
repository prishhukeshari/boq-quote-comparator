from datetime import datetime, timedelta, timezone
import pandas as pd
from core.bond_reconciler import reconcile_bonds
from core.boq_zero_rate_guard import find_zero_or_negative_rates
from core.erp_export_manifest import write_erp_manifest
from core.insurance_expiry import check_insurance_status
from core.invoice_dispute_flag import flag_invoice_dispute
from core.lead_time_variance import compute_delivery_variance
from core.outreach_cooldown import can_send_followup
from core.reply_rate_metrics import compute_reply_rate
from core.supplier_quote_gap import compute_l1_l2_gap_pct
from core.tender_win_tracker import summarize_win_ratio
from core.v15_suite import run_v15_checks

def test_phases_706_to_805(tmp_path):
    assert reconcile_bonds(500, 490)["matched"] is False
    assert check_insurance_status(-1) == "EXPIRED"
    lt = compute_delivery_variance(pd.DataFrame([{"supplier": "A", "promised_weeks": 2, "actual_weeks": 5}]))
    assert float(lt.loc[0, "variance_weeks"]) == 3.0
    assert compute_reply_rate(100, 10, 3)["reply_rate_pct"] == 10.0
    assert flag_invoice_dispute(True, False, False)["hold_payment"] is True
    assert len(find_zero_or_negative_rates(pd.DataFrame([{"item_id": "1", "unit_rate": 0.0}]))) == 1
    assert compute_l1_l2_gap_pct(200, 220) == 10.0
    now = datetime(2027, 1, 1, tzinfo=timezone.utc)
    assert can_send_followup((now - timedelta(days=5)).isoformat(), 4, now) is True
    assert can_send_followup((now - timedelta(days=1)).isoformat(), 4, now) is False
    assert summarize_win_ratio(2, 8)["win_rate_pct"] == 25.0
    m = write_erp_manifest("T-805", ["SAP", "ORACLE"], str(tmp_path / "m.json"))
    assert m.exists()
    assert run_v15_checks()["bond_ok"] is True
