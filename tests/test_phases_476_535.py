from datetime import datetime, timedelta, timezone
import pandas as pd
from core.boq_section_splitter import split_boq_by_discipline
from core.boq_weight_check import validate_boq_weights
from core.commercial_note import build_negotiation_note
from core.currency_peg_guard import check_peg_deviation
from core.erp_payload_validator import validate_erp_payload
from core.export_index_builder import build_export_index
from core.kpi_delta_card import format_kpi_delta
from core.lead_domain_health import summarize_domains
from core.outreach_batch_plan import plan_batches
from core.quote_outlier_iqr import detect_iqr_outliers
from core.reply_sla_timer import evaluate_reply_sla
from core.spec_keyword_match import score_spec_match
from core.supplier_quote_index import build_supplier_competitiveness
from core.tender_aging import compute_aging_buckets
from core.tender_checklist_json import write_tender_checklist
from core.v12_suite import run_v12_checks

def test_phases_476_to_535(tmp_path):
    boq = pd.DataFrame([
        {"item_code": "1", "discipline": "MEP", "qty": 10, "unit_rate": 100.0},
        {"item_code": "2", "discipline": "CIVIL", "qty": 10, "unit_rate": 100.0},
    ])
    assert set(split_boq_by_discipline(boq).keys()) == {"MEP", "CIVIL"}
    quotes = pd.DataFrame([
        {"item_id": "1", "supplier": "A", "unit_rate": 10.0},
        {"item_id": "1", "supplier": "B", "unit_rate": 12.0},
        {"item_id": "1", "supplier": "C", "unit_rate": 80.0},
    ])
    assert "HIGH" in detect_iqr_outliers(quotes)["iqr_flag"].values
    comp = build_supplier_competitiveness(quotes)
    assert comp.iloc[0]["supplier"] == "A"
    age = compute_aging_buckets((datetime.now(timezone.utc) - timedelta(days=10)).isoformat())
    assert age["bucket"] == "8-14d"
    assert score_spec_match("MV Cable IEC", "MV Cable IEC") == 1.0
    assert validate_boq_weights(boq)["skewed"] is False
    assert "Gulf" in build_negotiation_note("Gulf", 5.0)
    assert len(summarize_domains(pd.DataFrame([{"Email": "x@kw.com"}]))) == 1
    assert plan_batches(35, 7, 5)["weeks_needed"] == 1
    assert evaluate_reply_sla(6.0, 4.0) == "BREACH"
    assert check_peg_deviation("KWD", 3.25)["within_tol"] is True
    chk = write_tender_checklist("T-535", str(tmp_path / "chk.json"))
    assert chk.exists()
    assert validate_erp_payload({"VENDOR": "A", "CURRENCY": "KWD", "ITEMS": [1]})["valid"] is True
    assert format_kpi_delta(120, 100, "KWD")["pct"] == 20.0
    idx = build_export_index(str(tmp_path / "exp"), str(tmp_path / "exp/index.json"))
    assert idx.exists()
    assert "top_supplier" in run_v12_checks()
