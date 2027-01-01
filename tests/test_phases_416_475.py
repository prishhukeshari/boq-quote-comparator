from datetime import datetime, timedelta, timezone
import pandas as pd
from core.deadline_guard import evaluate_tender_deadline
from core.invoice_rounding import round_currency_amount
from core.quote_split_optimizer import recommend_split_award
from core.send_window_guard import is_within_send_window
from core.v11_suite import run_v11_checks

def test_phases_416_to_475():
    q = pd.DataFrame([
        {"item_id": "1", "supplier": "A", "unit_rate": 10.0},
        {"item_id": "1", "supplier": "B", "unit_rate": 12.0},
        {"item_id": "2", "supplier": "B", "unit_rate": 8.0},
    ])
    split = recommend_split_award(q, max_suppliers=2)
    assert len(split) == 2
    now = datetime(2027, 1, 1, 12, 0, tzinfo=timezone.utc)
    assert evaluate_tender_deadline((now + timedelta(hours=6)).isoformat(), now)["status"] == "URGENT"
    assert round_currency_amount(1.2349, "KWD") == 1.235
    assert is_within_send_window(10, 9, 17) is True
    assert is_within_send_window(23, 9, 17) is False
    assert run_v11_checks()["split_rows"] == 2
