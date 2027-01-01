from datetime import datetime, timedelta, timezone
import pandas as pd
from core.boq_section_splitter import split_boq_by_discipline
from core.boq_weight_check import validate_boq_weights
from core.commercial_note import build_negotiation_note
from core.currency_peg_guard import check_peg_deviation
from core.lead_domain_health import summarize_domains
from core.outreach_batch_plan import plan_batches
from core.quote_outlier_iqr import detect_iqr_outliers
from core.reply_sla_timer import evaluate_reply_sla
from core.spec_keyword_match import score_spec_match
from core.supplier_quote_index import build_supplier_competitiveness
from core.tender_aging import compute_aging_buckets

def run_v12_checks() -> dict:
    boq = pd.DataFrame([
        {"item_code": "1", "discipline": "MEP", "qty": 100, "unit_rate": 18.5},
        {"item_code": "2", "discipline": "CIVIL", "qty": 50, "unit_rate": 12.0},
    ])
    quotes = pd.DataFrame([
        {"item_id": "1", "supplier": "Gulf Cable", "unit_rate": 18.5},
        {"item_id": "1", "supplier": "Al-Noor MEP", "unit_rate": 19.2},
    ])
    sections = split_boq_by_discipline(boq)
    outliers = detect_iqr_outliers(quotes)
    comp = build_supplier_competitiveness(quotes)
    aging = compute_aging_buckets((datetime.now(timezone.utc) - timedelta(days=5)).isoformat())
    return {
        "sections": sorted(sections.keys()),
        "outlier_rows": int(len(outliers)),
        "top_supplier": str(comp.iloc[0]["supplier"]) if not comp.empty else "",
        "aging_bucket": aging["bucket"],
        "spec_match": score_spec_match("MV Cable 11kV IEC", "11kV Cable IEC"),
        "weight_check": validate_boq_weights(boq),
        "note": build_negotiation_note("Gulf Cable", 4.0, 5.0),
        "domains": int(len(summarize_domains(pd.DataFrame([{"Email": "a@kw.com"}])))),
        "batch_plan": plan_batches(200, 7, 5),
        "reply_sla": evaluate_reply_sla(2.0, 4.0),
        "peg": check_peg_deviation("KWD", 3.25),
    }
