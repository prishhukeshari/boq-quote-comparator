import pandas as pd
from core.bid_leveling import normalize_bid_totals
from core.currency_normalizer import normalize_offers_currency
from core.lead_enrichment_tags import tag_gcc_market
from core.margin_guard import check_retainer_margin
from core.po_draft_builder import build_po_summary
from core.quote_completeness_matrix import build_quote_coverage_matrix
from core.supplier_blacklist import filter_eligible_suppliers
from core.unit_audit import audit_units

def test_phases_55_to_74():
    q = pd.DataFrame([{"item_id": "1", "supplier": "A", "qty": 2, "unit_rate": 50.0}, {"item_id": "1", "supplier": "B", "qty": 1, "unit_rate": 90.0}])
    assert float(normalize_bid_totals(q)["line_total"].sum()) == 190.0
    assert check_retainer_margin(1500, 0, 2, 15)["profit_usd"] == 1470.0
    ok, blk = filter_eligible_suppliers(pd.DataFrame([{"supplier": "A"}, {"supplier": "BadCo"}]), {"badco"})
    assert len(ok) == 1 and len(blk) == 1
    fx_df = normalize_offers_currency(pd.DataFrame([{"supplier": "A", "base_price": 100.0}]), "KWD", "USD")
    assert float(fx_df.loc[0, "base_price_usd"]) == 325.0
    po = build_po_summary("T1", "A", "KWD", [{"qty": 2, "rate": 50}])
    assert po["total_amount"] == 100.0
    tagged = tag_gcc_market(pd.DataFrame([{"Email": "bids@kw.com"}]))
    assert tagged.loc[0, "Market"] == "Kuwait"
    assert audit_units(pd.DataFrame([{"unit": "nos"}])).loc[0, "normalized_unit"] == "PCS"
    assert int(build_quote_coverage_matrix(q).loc[0, "suppliers_quoted"]) == 2
