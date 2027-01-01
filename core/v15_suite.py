from datetime import datetime, timedelta, timezone
import pandas as pd
from core.bond_reconciler import reconcile_bonds
from core.boq_zero_rate_guard import find_zero_or_negative_rates
from core.insurance_expiry import check_insurance_status
from core.invoice_dispute_flag import flag_invoice_dispute
from core.lead_time_variance import compute_delivery_variance
from core.outreach_cooldown import can_send_followup
from core.reply_rate_metrics import compute_reply_rate
from core.supplier_quote_gap import compute_l1_l2_gap_pct
from core.tender_win_tracker import summarize_win_ratio

def run_v15_checks() -> dict:
    lt = compute_delivery_variance(pd.DataFrame([{"supplier": "Gulf Cable", "promised_weeks": 3, "actual_weeks": 4}]))
    zero_rows = find_zero_or_negative_rates(pd.DataFrame([{"item_id": "1", "unit_rate": 10.0}]))
    old_ts = (datetime.now(timezone.utc) - timedelta(days=6)).isoformat()
    return {
        "bond_ok": reconcile_bonds(1000, 1000)["matched"],
        "insurance": check_insurance_status(30),
        "delivery_var": float(lt.loc[0, "variance_weeks"]),
        "reply_metrics": compute_reply_rate(50, 6, 2),
        "dispute": flag_invoice_dispute(False, False, False),
        "zero_rate_count": int(len(zero_rows)),
        "l1_l2_gap_pct": compute_l1_l2_gap_pct(1000, 1080),
        "can_followup": can_send_followup(old_ts, 4),
        "win_ratio": summarize_win_ratio(3, 10),
    }
