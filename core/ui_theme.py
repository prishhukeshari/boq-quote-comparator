import streamlit as st

def apply_enterprise_header(title: str = "BOQ Quote Comparator", subtitle: str = "GCC EPC Bid Matrix, Split Awards & Audit Trail"):
    st.set_page_config(page_title=title, layout="wide")
    st.markdown(
        f"""
        <div style="padding:14px 18px;border-radius:10px;border:1px solid #d1d5db;background:linear-gradient(90deg,#0f172a 0%,#1e293b 100%);color:#f8fafc;margin-bottom:12px;">
            <div style="display:flex;justify-content:space-between;align-items:center;gap:12px;">
                <div>
                    <div style="font-size:21px;font-weight:700;letter-spacing:0.2px;">{title}</div>
                    <div style="font-size:12.5px;color:#cbd5e1;margin-top:2px;">{subtitle}</div>
                </div>
                <div style="font-size:11.5px;padding:4px 10px;border-radius:999px;background:#1e3a5f;color:#93c5fd;border:1px solid #3b82f6;">
                    GCC EPC MODE
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

def render_kpi_strip(cards: list[tuple[str, str, str]]):
    if not cards:
        return
    cols = st.columns(len(cards))
    for col, (label, value, delta) in zip(cols, cards):
        with col:
            st.metric(label=label, value=value, delta=delta)
