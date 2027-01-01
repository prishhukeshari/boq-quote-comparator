import pandas as pd
import streamlit as st
from core.audit_workflow import STAGES, can_transition, log_audit_event
from core.excel_exporter import export_intelligence_workbook
from core.pipeline_runner import run_intelligence_pipeline

st.set_page_config(page_title="BOQ Procurement Intelligence v2", layout="wide")
st.title("BOQ Procurement Intelligence v2")

currency = st.selectbox("Currency", ["KWD", "OMR", "BHD", "USD", "SAR"])
boq_df = pd.DataFrame([{"item_code": "BOQ-1", "description": "MV Cable 11kV 3x185mm2 IEC", "unit": "M", "qty": 100}])
quotes_df = pd.DataFrame([{"item_id": "1", "supplier": "Gulf Cable", "description": "11kV Cable IEC", "unit": "M", "qty": 100, "unit_rate": 18.5}, {"item_id": "1", "supplier": "Al-Noor MEP", "description": "11kV Cable IEC", "unit": "M", "qty": 100, "unit_rate": 21.0}])
offers_df = pd.DataFrame([{"supplier": "Gulf Cable", "base_price": 1850, "payment_days": 45, "warranty_months": 24, "delivery_weeks": 3}, {"supplier": "Al-Noor MEP", "base_price": 2100, "payment_days": 60, "warranty_months": 12, "delivery_weeks": 2}])

res = run_intelligence_pipeline(boq_df, quotes_df, offers_df, currency=currency)
c1, c2, c3, c4 = st.columns(4)
c1.metric("Total Quoted", f"{res['kpis']['total_quoted']} {currency}")
c2.metric("Lowest Eligible", res["kpis"]["lowest_eligible_supplier"])
c3.metric("Best Value", res["kpis"]["best_value_supplier"])
c4.metric("Split Savings", f"{res['kpis']['split_savings']} {currency}")

t1, t2, t3, t4 = st.tabs(["Commercial Eval", "BOQ Matches", "Negotiation Playbook", "Audit & Export"])
with t1: st.dataframe(res["evaluated"], use_container_width=True)
with t2: st.dataframe(res["matches"], use_container_width=True)
with t3: st.dataframe(res["playbook"], use_container_width=True)
with t4:
    actor = st.text_input("Reviewer", "Priyansh")
    stage_from = st.selectbox("Current Stage", STAGES[:-1])
    stage_to = st.selectbox("Next Stage", STAGES[1:])
    if st.button("Record Approval"):
        if can_transition(stage_from, stage_to):
            log_audit_event("TND-001", actor, "Procurement", f"{stage_from}->{stage_to}")
            st.success("Audit event recorded.")
        else:
            st.error("Invalid stage transition.")
    if st.button("Export Excel Report"):
        p = export_intelligence_workbook(res)
        st.success(f"Exported to {p}")
