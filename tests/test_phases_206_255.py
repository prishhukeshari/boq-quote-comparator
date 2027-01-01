from core.price_history import PriceHistoryEngine
from core.v7_suite import run_v7_checks

def test_phases_206_to_255(tmp_path):
    res = run_v7_checks()
    assert res["rfp"]["qualified"] is True
    assert res["spread_pct"] == 25.0
    assert res["capacity"]["fits_capacity"] is True
    assert res["milestones"]["balanced"] is True
    assert res["daily_cap"] == 7
    eng = PriceHistoryEngine(tmp_path / "hist.db")
    import pandas as pd
    eng.record_quotes(pd.DataFrame([{"description": "MV Cable 11kV", "unit": "M", "supplier": "S1", "unit_rate": 20.0}]), currency="KWD")
    bm = eng.benchmark_rate("MV Cable 11kV", 21.0, currency="KWD")
    assert bm["status"] == "NORMAL"
