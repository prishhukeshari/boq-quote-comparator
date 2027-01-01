import pandas as pd
from core.boq_completeness import audit_boq_completeness
from core.csv_schema_guard import ensure_lead_schema
from core.executive_summary_md import render_executive_brief
from core.release_manifest import write_release_manifest

def test_phases_41_to_44(tmp_path):
    leads = ensure_lead_schema(pd.DataFrame([{"Email": " BUYER@KW.COM "}]))
    assert leads.loc[0, "Email"] == "buyer@kw.com" and leads.loc[0, "Outreach_Stage"] == "New"
    comp = audit_boq_completeness(
        pd.DataFrame([{"item_code": "A1"}, {"item_code": "A2"}]),
        pd.DataFrame([{"item_id": "A1"}]),
    )
    assert comp["coverage_pct"] == 50.0 and comp["missing_count"] == 1
    brief = render_executive_brief("TND-41", "KWD", {"total_quoted": 1000, "best_value_supplier": "S1"}, 0)
    assert "TND-41" in brief
    manifest = write_release_manifest("v2.44", str(tmp_path / "manifest.json"))
    assert manifest.exists()
