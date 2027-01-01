import pandas as pd
from core.boq_reconciler import reconcile_boq_totals
from core.suppression_sync import filter_suppressed_leads
from core.v9_suite import run_v9_checks
from core.validity_guard import flag_expiring_quotes
from core.variation_order import summarize_variation_orders
from core.zip_packager import create_exports_zip

def test_phases_306_to_355(tmp_path):
    vo = summarize_variation_orders(pd.DataFrame([{"amount": 100, "status": "APPROVED"}, {"amount": 50, "status": "PENDING"}]))
    assert vo["approved_amount"] == 100.0 and vo["pending_amount"] == 50.0
    exp = flag_expiring_quotes(pd.DataFrame([{"supplier": "A", "validity_days": 7}]), min_days=15)
    assert bool(exp.loc[0, "expiring_soon"]) is True
    clean, removed = filter_suppressed_leads(pd.DataFrame([{"Email": "x@kw.com"}, {"Email": "y@kw.com"}]), {"x@kw.com"})
    assert removed == 1 and len(clean) == 1
    rec = reconcile_boq_totals(pd.DataFrame([{"qty": 10}]), pd.DataFrame([{"qty": 10, "unit_rate": 5.0}]))
    assert rec["quoted_total"] == 50.0
    zpath = create_exports_zip(str(tmp_path / "exp"), str(tmp_path / "bundle.zip"))
    assert zpath.exists()
    assert run_v9_checks()["active_leads"] == 1
