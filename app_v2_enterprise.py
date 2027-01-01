import pandas as pd
import streamlit as st
from core.master_suite import run_full_enterprise_suite

st.set_page_config(page_title="BOQ Procurement Intelligence Enterprise", layout="wide")
st.title("BOQ Procurement Intelligence ? Enterprise Suite")
currency = st.selectbox("Currency", ["KWD", "OMR", "BHD", "USD", "SAR"])
tender_id = st.text_input("Tender ID", "TND-KWT-101")
boq_df = pd.DataFrame([{"item_code": "BOQ-1", "description": "MV Cable 11kV IEC", "unit": "M", "qty": 100}])
quotes_df = pd.DataFrame([
    {"item_id": "BOQ-1", "supplier": "Gulf Cable", "description": "11kV Cable IEC", "unit": "M", "qty": 100, "unit_rate": 18.5},
    {"item_id": "BOQ-1", "supplier": "Al-Noor MEP", "description": "11kV Cable IEC", "unit": "M", "qty": 100, "unit_rate": 11.0},
])
offers_df = pd.DataFrame([
    {"supplier": "Gulf Cable", "base_price": 1850, "discount_pct": 5, "payment_days": 45, "warranty_months": 24, "delivery_weeks": 3, "validity_days": 45},
    {"supplier": "Al-Noor MEP", "base_price": 1100, "discount_pct": 0, "payment_days": 15, "warranty_months": 6, "delivery_weeks": 9, "validity_days": 15},
])
out = run_full_enterprise_suite(tender_id, boq_df, quotes_df, offers_df, currency=currency)
k = out["pipeline"]["kpis"]
c1, c2, c3, c4 = st.columns(4)
c1.metric("Total Quoted", f"{k['total_quoted']} {currency}")
c2.metric("Lowest Eligible", k["lowest_eligible_supplier"])
c3.metric("Best Value", k["best_value_supplier"])
c4.metric("Completeness", f"{out['completeness']['coverage_pct']}%")
tabs = st.tabs(["Scorecard", "Anomalies", "Compliance", "Risk & Terms", "Artifacts"])
with tabs[0]: st.dataframe(out["scorecard"], use_container_width=True)
with tabs[1]: st.dataframe(out["anomalies"], use_container_width=True)
with tabs[2]: st.dataframe(out["compliance"], use_container_width=True)
with tabs[3]: st.dataframe(out["risks"].merge(out["terms"], on="supplier"), use_container_width=True)
with tabs[4]: st.json(out["artifacts"])
