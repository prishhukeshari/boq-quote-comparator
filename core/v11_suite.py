from datetime import datetime, timedelta, timezone
import pandas as pd
from core.deadline_guard import evaluate_tender_deadline
from core.invoice_rounding import round_currency_amount
from core.quote_split_optimizer import recommend_split_award
from core.send_window_guard import is_within_send_window

def run_v11_checks() -> dict:
    quotes = pd.DataFrame([
        {"item_id": "1", "supplier": "Gulf Cable", "unit_rate": 18.5},
        {"item_id": "1", "supplier": "Al-Noor MEP", "unit_rate": 19.2},
        {"item_id": "2", "supplier": "Al-Noor MEP", "unit_rate": 11.0},
    ])
    split = recommend_split_award(quotes, max_suppliers=2)
    future_iso = (datetime.now(timezone.utc) + timedelta(hours=48)).isoformat()
    dl = evaluate_tender_deadline(future_iso)
    return {
        "split_rows": int(len(split)),
        "deadline_status": dl["status"],
        "rounded_kwd": round_currency_amount(12.3456, "KWD"),
        "window_open": is_within_send_window(10, 9, 17),
    }
