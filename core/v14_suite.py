import pandas as pd
from core.addendum_diff import diff_boq_versions
from core.boq_rounding_check import find_rounding_discrepancies
from core.quote_currency_variance import compute_currency_impact
from core.reply_stage_router import route_reply_to_stage
from core.supplier_quote_lateness import flag_late_submissions
from core.tender_qa_tracker import summarize_qa_log
from core.warranty_compliance import check_warranty_sla

def run_v14_checks() -> dict:
    old_boq = pd.DataFrame([{"item_code": "1", "qty": 100}])
    new_boq = pd.DataFrame([{"item_code": "1", "qty": 120}])
    fx = compute_currency_impact(pd.DataFrame([{"supplier": "A", "base_price": 100, "fx_rate": 3.25}]))
    return {
        "warranty": check_warranty_sla(24, 24),
        "diff_rows": int(len(diff_boq_versions(old_boq, new_boq))),
        "stage": route_reply_to_stage("Let us do a pilot call"),
        "qa": summarize_qa_log(pd.DataFrame([{"status": "ANSWERED"}])),
        "lateness": flag_late_submissions(12, 14),
        "rounding_issues": int(len(find_rounding_discrepancies(pd.DataFrame([{"qty": 2, "unit_rate": 5.0, "line_total": 10.0}])))),
        "fx_converted": float(fx.loc[0, "converted"]),
    }
