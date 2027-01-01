import pandas as pd
from core.addendum_tracker import summarize_addendums
from core.bank_guarantee import compute_bg_schedule
from core.crm_reply_tagger import tag_replies_dataframe
from core.pilot_readiness import score_pilot_readiness
from core.quote_revision_log import compare_revisions
from core.repo_audit import audit_repo_layout

def run_v10_checks() -> dict:
    layout = audit_repo_layout(".")
    adds = summarize_addendums(pd.DataFrame([{"qty_delta": 10, "cost_delta": 150.0}]))
    bgs = compute_bg_schedule(100000, 10, 10)
    replies = tag_replies_dataframe(pd.DataFrame([{"reply_text": "Send us a pilot sample"}]))
    rev = compare_revisions(
        pd.DataFrame([{"item_id": "1", "supplier": "Gulf Cable", "unit_rate": 18.0}]),
        pd.DataFrame([{"item_id": "1", "supplier": "Gulf Cable", "unit_rate": 17.1}]),
    )
    readiness = score_pilot_readiness(
        layout["core_count"],
        layout["test_count"],
        has_db=True,
        has_workflow=layout["has_workflow"],
    )
    return {
        "addendums": adds,
        "bank_guarantees": bgs,
        "reply_tag": str(replies.loc[0, "crm_tag"]),
        "revision_rows": int(len(rev)),
        "readiness": readiness,
    }
