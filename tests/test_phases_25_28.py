import pandas as pd
from core.contract_checker import validate_tender_compliance
from core.lead_segmenter import segment_leads
from core.proposal_builder import build_pilot_proposal
from core.quote_normalizer import normalize_quote_columns

def test_phases_25_to_28():
    raw = pd.DataFrame([{"Vendor": "Gulf MEP", "UOM": "nos", "Qnty": "5", "Rate": "20.5"}])
    norm = normalize_quote_columns(raw)
    assert "supplier" in norm.columns and norm.loc[0, "unit_rate"] == 20.5
    comp = validate_tender_compliance(pd.DataFrame([{"supplier": "Gulf MEP", "warranty_months": 6, "delivery_weeks": 10, "validity_days": 15}]))
    assert not bool(comp.loc[0, "compliant"])
    segs = segment_leads(pd.DataFrame([{"Email": "tenders@kw.com", "Role_Hint": "Tenders"}]))
    assert segs.loc[0, "Segment"] == "Estimation_QS"
    prop = build_pilot_proposal("Kuwait EPC", 1500, "KWD", "Priyansh")
    assert "Priyansh" in prop
