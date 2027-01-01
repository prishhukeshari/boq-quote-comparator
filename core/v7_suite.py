from core.domain_reputation import estimate_daily_cap
from core.outreach_ab_test import pick_subject_variant
from core.payment_milestones import build_milestone_split
from core.rfp_scorer import score_rfp_compliance
from core.supplier_capacity import check_capacity_fit
from core.tender_bid_spread import compute_bid_spread_pct

def run_v7_checks() -> dict:
    return {
        "rfp": score_rfp_compliance(10, 10, 82.0),
        "spread_pct": compute_bid_spread_pct([100.0, 125.0]),
        "capacity": check_capacity_fit(50000, 100000),
        "milestones": build_milestone_split(),
        "daily_cap": estimate_daily_cap(10, 7),
        "subject_sample": pick_subject_variant(0).format(company="Kuwait EPC"),
    }
