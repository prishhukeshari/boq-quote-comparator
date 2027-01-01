import pandas as pd
import streamlit as st
from core.enterprise_v3 import run_v3_enterprise
from core.outreach_summary_card import build_outreach_card

st.set_page_config(page_title="BOQ Intelligence v3", layout="wide")
st.title("BOQ Procurement Intelligence ? v3 (Phases 1-100)")

col_a, col_b, col_c = st.columns(3)
currency = col_a.selectbox("Currency", ["KWD", "OMR", "BHD", "USD", "SAR"])
tender_id = col_b.text_input("Tender ID", "TND-KWT-2027")
monthly_tenders = col_c.number_input("Monthly Tenders", min_value=1, max_value=100, value=6)

up_boq = st.file_uploader("Upload BOQ CSV", type=["csv"])
up_quotes = st.file_uploader("Upload Quotes CSV", type=["csv"])

boq_df = pd.read_csv(up_boq) if up_boq else pd.DataFrame([{"item_code": "BOQ-1", "description": "MV Cable 11kV IEC", "unit": "M", "qty": 100}])
quotes_df = pd.read_csv(up_quotes) if up_quotes else pd.DataFrame([
    {"item_id": "BOQ-1", "supplier": "Gulf Cable", "description": "11kV Cable IEC", "unit": "M", "qty": 100, "unit_rate": 18.5},
    {"item_id": "BOQ-1", "supplier": "Al-Noor MEP", "description": "11kV Cable IEC", "unit": "M", "qty": 100, "unit_rate": 11.0},
])
offers_df = pd.DataFrame([
    {"supplier": "Gulf Cable", "base_price": 1850, "discount_pct": 5, "payment_days": 45, "warranty_months": 24, "delivery_weeks": 3, "validity_days": 45},
    {"supplier": "Al-Noor MEP", "base_price": 1100, "discount_pct": 0, "payment_days": 15, "warranty_months": 6, "delivery_weeks": 9, "validity_days": 15},
])

out = run_v3_enterprise(tender_id, boq_df, quotes_df, offers_df, currency=currency, monthly_tenders=int(monthly_tenders))
k = out["package"]["kpis"]
m1, m2, m3, m4 = st.columns(4)
m1.metric("Total Quoted", f"{k['total_quoted']} {currency}")
m2.metric("Best Value", k["best_value_supplier"])
m3.metric("Recommended Tier", f"${out['tier']['monthly_usd']}/mo")
m4.metric("DB History Rows", out["db_stats"]["rows"])

t1, t2, t3 = st.tabs(["Sensitivity", "Package Artifacts", "Outreach Funnel"])
with t1: st.dataframe(out["sensitivity"], use_container_width=True)
with t2: st.json(out["package"]["artifacts"])
with t3: st.json(build_outreach_card())

# Enterprise KPI strip helper ready via core.ui_theme.render_kpi_strip
