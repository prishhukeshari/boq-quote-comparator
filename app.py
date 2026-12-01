import io
import os
import re
import pandas as pd
import streamlit as st
from engine import CURRENCIES, format_money, compare_quotes
from exporter import generate_cs_excel
from pdf_parser import extract_quote_from_pdf
from file_mapper import (
    get_sheet_names,
    smart_load_table,
    auto_detect_mapping,
    apply_mapping,
)

st.set_page_config(
    page_title="BOQ & Supplier Quote Comparator",
    page_icon="📊",
    layout="wide",
)

# KPI numbers cut na hon (sidebar open rehne par bhi full figures dikhein)
st.markdown(
    """
    <style>
    [data-testid="stMetricValue"] {
        font-size: 1.35rem;
        white-space: normal;
        overflow-wrap: anywhere;
    }
    [data-testid="stMetricLabel"] p {
        white-space: normal;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


def make_excel_template(df: pd.DataFrame) -> bytes:
    buf = io.BytesIO()
    with pd.ExcelWriter(buf, engine="openpyxl") as writer:
        df.to_excel(writer, index=False)
    buf.seek(0)
    return buf.getvalue()


def clean_supplier_name(filename: str) -> str:
    name = os.path.splitext(filename)[0]
    for prefix in ("messy_quote_", "quote_", "Quote_", "QUOTE_"):
        if name.startswith(prefix):
            name = name[len(prefix):]
    return name.replace("_", " ").strip()


def get_demo_data(currency_code: str):
    """Currency ke hisaab se realistic demo BOQ, 3 supplier quotes (with sample risk flags) aur commercial terms."""
    if currency_code == "INR":
        m_df = pd.DataFrame([
            {"Item_Code": "BOQ-01", "Description": "TMT Steel Bars Fe550D (12mm)", "Unit": "MT", "Qty": 25, "Estimated_Rate": 58000, "Tax_Percent": 18},
            {"Item_Code": "BOQ-02", "Description": "PVC Conduit Pipes (25mm Heavy)", "Unit": "Meter", "Qty": 1200, "Estimated_Rate": 45, "Tax_Percent": 18},
            {"Item_Code": "BOQ-03", "Description": "Copper Armoured Cable 4C x 16sqmm", "Unit": "Meter", "Qty": 500, "Estimated_Rate": 620, "Tax_Percent": 18},
            {"Item_Code": "BOQ-04", "Description": "LED Highbay Light 150W IP65", "Unit": "Nos", "Qty": 40, "Estimated_Rate": 4200, "Tax_Percent": 18},
            {"Item_Code": "BOQ-05", "Description": "Marine Plywood 19mm BWP Grade", "Unit": "Sqft", "Qty": 800, "Estimated_Rate": 115, "Tax_Percent": 18},
        ])
        rates_map = {
            "Sharma Infra Traders": [57200, 44, 635, 4100, 118],
            "Bharat Build Supply":  [58500, 41, 595, 5200, 110],  # BOQ-04 Over-Budget (+23.8%)
            "Apex Industrial Mart": [56800, 46, 610, 2950, 120],  # BOQ-04 Abnormally Low (-29.8%)
        }
        demo_terms = {
            "Sharma Infra Traders": {"Delivery": "7 Days", "Payment_Terms": "30 Days Credit", "Validity": "30 Days", "Remarks": "IS-certified stock"},
            "Bharat Build Supply":  {"Delivery": "10 Days", "Payment_Terms": "45 Days Credit", "Validity": "30 Days", "Remarks": "High LED rate"},
            "Apex Industrial Mart": {"Delivery": "14 Days", "Payment_Terms": "50% Advance", "Validity": "15 Days", "Remarks": "Verify LED make"},
        }
        tax_pct = 18.0
    else:
        m_df = pd.DataFrame([
            {"Item_Code": "MEP-01", "Description": "XLPE Armoured Power Cable 4C x 50sqmm", "Unit": "Meter", "Qty": 800, "Estimated_Rate": 12.500, "Tax_Percent": 0},
            {"Item_Code": "MEP-02", "Description": "Galvanized Steel Cable Tray 300x50mm", "Unit": "Meter", "Qty": 450, "Estimated_Rate": 4.250, "Tax_Percent": 0},
            {"Item_Code": "MEP-03", "Description": "Industrial Explosion-Proof LED Floodlight 200W", "Unit": "Nos", "Qty": 60, "Estimated_Rate": 48.000, "Tax_Percent": 0},
            {"Item_Code": "MEP-04", "Description": "Seamless Carbon Steel Pipe Sch40 (4 inch)", "Unit": "Meter", "Qty": 300, "Estimated_Rate": 18.750, "Tax_Percent": 0},
            {"Item_Code": "MEP-05", "Description": "Main Distribution Board 400A IP65", "Unit": "Set", "Qty": 6, "Estimated_Rate": 420.000, "Tax_Percent": 0},
        ])
        rates_map = {
            "Al-Ahmadi Trading Co":   [12.100, 4.400, 33.500, 19.100, 410.000],  # MEP-03 Abnormally Low (-30.2%)
            "Gulf Industrial Supply": [12.750, 3.950, 59.500, 17.850, 425.000],  # MEP-03 Over-Budget (+24.0%)
            "Kuwait Prime MEP LLC":   [11.900, 4.300, 45.250, 18.900, 405.000],
        }
        demo_terms = {
            "Al-Ahmadi Trading Co":   {"Delivery": "2 Weeks", "Payment_Terms": "50% Advance", "Validity": "15 Days", "Remarks": "Verify EX-proof LED spec"},
            "Gulf Industrial Supply": {"Delivery": "Ex-Stock", "Payment_Terms": "30 Days Credit", "Validity": "30 Days", "Remarks": "KOC approved makes"},
            "Kuwait Prime MEP LLC":   {"Delivery": "10 Days", "Payment_Terms": "30 Days PDC", "Validity": "30 Days", "Remarks": "Complete compliance"},
        }
        tax_pct = CURRENCIES[currency_code]["default_tax"]

    s_dfs = {}
    for sup, rates in rates_map.items():
        df = m_df[["Item_Code", "Description", "Unit", "Qty"]].copy()
        df["Quoted_Rate"] = rates
        df["Tax_Percent"] = tax_pct
        s_dfs[sup] = df
    return m_df, s_dfs, demo_terms


def _pick_col(label: str, columns: list, default_col, key: str):
    options = ["-- Not Mapped --"] + columns
    idx = (columns.index(default_col) + 1) if (default_col in columns) else 0
    choice = st.selectbox(label, options=options, index=idx, key=key)
    return None if choice == "-- Not Mapped --" else choice


def render_smart_file_mapper(uploaded_file, role: str, key_prefix: str):
    sheets = get_sheet_names(uploaded_file)
    selected_sheet = None
    if len(sheets) > 1:
        selected_sheet = st.selectbox("Select Sheet", options=sheets, index=0, key=f"{key_prefix}_sheet")
    elif len(sheets) == 1:
        selected_sheet = sheets[0]

    _, auto_hdr_idx, _ = smart_load_table(uploaded_file, sheet_name=selected_sheet)
    hdr_row_1based = st.number_input(
        "Header Row (Excel Row #)",
        min_value=1,
        max_value=50,
        value=int(auto_hdr_idx) + 1,
        step=1,
        key=f"{key_prefix}_hdr_{selected_sheet}",
    )

    raw_df, _, _ = smart_load_table(
        uploaded_file,
        sheet_name=selected_sheet,
        header_row_override=int(hdr_row_1based) - 1,
    )
    cols = list(raw_df.columns)
    auto_map = auto_detect_mapping(cols, role=role)

    if role == "boq":
        c1, c2, c3 = st.columns(3)
        with c1:
            m_code = _pick_col("Item Code *", cols, auto_map.get("Item_Code"), f"{key_prefix}_code")
            m_desc = _pick_col("Description", cols, auto_map.get("Description"), f"{key_prefix}_desc")
        with c2:
            m_unit = _pick_col("Unit / UOM", cols, auto_map.get("Unit"), f"{key_prefix}_unit")
            m_qty = _pick_col("Quantity *", cols, auto_map.get("Qty"), f"{key_prefix}_qty")
        with c3:
            m_est = _pick_col("Estimated Rate *", cols, auto_map.get("Estimated_Rate"), f"{key_prefix}_est")
            m_tax = _pick_col("Tax / VAT % (Optional)", cols, auto_map.get("Tax_Percent"), f"{key_prefix}_tax")

        mapping = {
            "Item_Code": m_code,
            "Description": m_desc,
            "Unit": m_unit,
            "Qty": m_qty,
            "Estimated_Rate": m_est,
            "Tax_Percent": m_tax,
        }
        missing = [k for k in ("Item_Code", "Qty", "Estimated_Rate") if not mapping.get(k)]
    else:
        c1, c2, c3 = st.columns(3)
        with c1:
            m_code = _pick_col("Item Code *", cols, auto_map.get("Item_Code"), f"{key_prefix}_code")
        with c2:
            m_rate = _pick_col("Quoted Unit Rate *", cols, auto_map.get("Quoted_Rate"), f"{key_prefix}_rate")
        with c3:
            m_tax = _pick_col("Tax / VAT % (Optional)", cols, auto_map.get("Tax_Percent"), f"{key_prefix}_tax")

        mapping = {
            "Item_Code": m_code,
            "Quoted_Rate": m_rate,
            "Tax_Percent": m_tax,
        }
        missing = [k for k in ("Item_Code", "Quoted_Rate") if not mapping.get(k)]

    if missing:
        st.error(f"Missing required mapping for **{uploaded_file.name}**: {', '.join(missing)}")
        return pd.DataFrame(), False, missing

    clean_df = apply_mapping(raw_df, mapping, role=role)
    st.caption(f"Detected **{len(clean_df)}** valid line items from `{uploaded_file.name}` (Header Row {int(hdr_row_1based)}).")
    return clean_df, True, []


def _needs_mapping_attention(file_obj, role: str) -> bool:
    try:
        raw_df, _, _ = smart_load_table(file_obj)
        auto_map = auto_detect_mapping(list(raw_df.columns), role=role)
        req = ("Item_Code", "Qty", "Estimated_Rate") if role == "boq" else ("Item_Code", "Quoted_Rate")
        return any(not auto_map.get(k) for k in req)
    except Exception:
        return True


# --- Header ---
st.title("📊 Automated BOQ & Supplier Quote Comparator")
st.caption("Upload any Master BOQ and supplier quotations (Excel, CSV, or PDF) — messy headers auto-map for instant L1/L2/L3 rankings, risk alerts, commercial terms, and a 4-sheet Excel Comparative Statement.")

# --- Sidebar ---
with st.sidebar:
    st.header("1. Project & Currency Setup")
    project_name = st.text_input("Project / Tender Name", value="MEP Supply Package — BOQ Evaluation")
    prepared_by = st.text_input("Prepared By / Company (Optional)", value="")

    currency_code = st.selectbox(
        "Currency",
        options=list(CURRENCIES.keys()),
        index=0,  # Default: KWD
        format_func=lambda c: CURRENCIES[c]["name"],
    )
    curr_cfg = CURRENCIES[currency_code]

    tax_mode = st.selectbox(
        "Tax / VAT / GST Basis",
        options=[
            "Use File Tax Column (Auto)",
            "0% (Tax Exempt)",
            "5% (GCC VAT)",
            "18% (India GST)",
            "Custom %",
        ],
        index=0,
    )

    if tax_mode == "Use File Tax Column (Auto)":
        tax_override = None
    elif tax_mode == "0% (Tax Exempt)":
        tax_override = 0.0
    elif tax_mode == "5% (GCC VAT)":
        tax_override = 5.0
    elif tax_mode == "18% (India GST)":
        tax_override = 18.0
    else:
        tax_override = st.number_input("Custom Tax %", min_value=0.0, max_value=100.0, value=float(curr_cfg["default_tax"]), step=0.5)

    tax_label_choice = st.selectbox(
        "Tax Label",
        options=[f"Auto ({curr_cfg['tax_label']})", "VAT", "GST", "Tax"],
        index=0,
    )
    tax_label = curr_cfg["tax_label"] if tax_label_choice.startswith("Auto") else tax_label_choice

    st.divider()
    st.header("2. Upload Files")
    master_file = st.file_uploader("Master BOQ (.xlsx / .csv)", type=["xlsx", "csv"])
    quote_files = st.file_uploader(
        "Supplier Quotes (.xlsx / .csv / .pdf)",
        type=["xlsx", "csv", "pdf"],
        accept_multiple_files=True,
    )

    st.divider()
    st.header("3. Quick Demo")
    use_demo = st.checkbox("Load Sample Data (Demo)", value=False)
    st.caption("Tip: With Demo ticked, you can also upload messy Excel or PDF quotes above to compare against demo vendors.")

    st.divider()
    st.header("4. Risk Alert Thresholds")
    low_pct_abs = st.slider(
        "Flag Abnormally Low (% below Est.)",
        min_value=5,
        max_value=60,
        value=25,
        step=5,
        help="Rates more than this % below your internal estimate are flagged as High Risk (possible typo or substandard spec).",
    )
    high_pct_abs = st.slider(
        "Flag Over-Budget (% above Est.)",
        min_value=5,
        max_value=60,
        value=20,
        step=5,
        help="Rates more than this % above your internal estimate are flagged as Medium Risk.",
    )
    low_flag_pct = -float(low_pct_abs)
    high_flag_pct = float(high_pct_abs)

    st.divider()
    st.header("5. Standard Templates")
    boq_tpl = pd.DataFrame([
        {"Item_Code": "BOQ-01", "Description": "Sample Item Description", "Unit": "Nos", "Qty": 10, "Estimated_Rate": 100.0, "Tax_Percent": curr_cfg["default_tax"]}
    ])
    quote_tpl = pd.DataFrame([
        {"Item_Code": "BOQ-01", "Description": "Sample Item Description", "Unit": "Nos", "Qty": 10, "Quoted_Rate": 95.0, "Tax_Percent": curr_cfg["default_tax"]}
    ])
    st.download_button(
        "⬇️ Master BOQ Template",
        data=make_excel_template(boq_tpl),
        file_name="template_master_boq.xlsx",
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        use_container_width=True,
    )
    st.download_button(
        "⬇️ Supplier Quote Template",
        data=make_excel_template(quote_tpl),
        file_name="template_supplier_quote.xlsx",
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        use_container_width=True,
    )

# --- Load & Map Data Logic ---
master_df = None
supplier_dfs = {}
pdf_info = {}
default_terms_map = {}

excel_quote_files = [qf for qf in (quote_files or []) if not qf.name.lower().endswith(".pdf")]
pdf_quote_files = [qf for qf in (quote_files or []) if qf.name.lower().endswith(".pdf")]

if master_file and not quote_files:
    st.info("Master BOQ uploaded! Now upload at least one **Supplier Quote (.xlsx / .csv / .pdf)** in the left sidebar to run the comparison.")
    st.stop()

if master_file and quote_files:
    needs_attention = _needs_mapping_attention(master_file, "boq") or any(
        _needs_mapping_attention(qf, "quote") for qf in excel_quote_files
    )
    exp_label = (
        "⚠️ Action Needed: Map Missing Columns"
        if needs_attention
        else "🔧 Smart File & Column Mapping (Auto-Detected — Click to Adjust)"
    )

    all_valid = True
    with st.expander(exp_label, expanded=needs_attention):
        st.markdown(f"#### Master BOQ — `{master_file.name}`")
        master_df, boq_ok, _ = render_smart_file_mapper(master_file, role="boq", key_prefix=f"boq_{master_file.name}")
        if not boq_ok or master_df.empty:
            all_valid = False

        if excel_quote_files:
            st.divider()
            for idx, qf in enumerate(excel_quote_files):
                sup_name = clean_supplier_name(qf.name)
                if sup_name in supplier_dfs:
                    sup_name = f"{sup_name} ({idx + 1})"
                st.markdown(f"#### Supplier Quote: {sup_name} — `{qf.name}`")
                q_df, q_ok, _ = render_smart_file_mapper(qf, role="quote", key_prefix=f"q_{idx}_{qf.name}")
                if not q_ok:
                    all_valid = False
                else:
                    supplier_dfs[sup_name] = q_df

    if not all_valid:
        st.warning("Please map the required columns marked with `*` above to generate the comparison.")
        st.stop()

    for idx, qf in enumerate(pdf_quote_files):
        sup_name = clean_supplier_name(qf.name)
        if sup_name in supplier_dfs:
            sup_name = f"{sup_name} (PDF {idx + 1})"
        pdf_df, method, warns = extract_quote_from_pdf(qf, master_df=master_df)
        supplier_dfs[sup_name] = pdf_df
        pdf_info[sup_name] = {"filename": qf.name, "method": method, "warnings": warns}

elif use_demo:
    master_df, supplier_dfs, default_terms_map = get_demo_data(currency_code)

    if excel_quote_files:
        needs_attention = any(_needs_mapping_attention(qf, "quote") for qf in excel_quote_files)
        exp_label = (
            "⚠️ Action Needed: Map Uploaded Quote Columns"
            if needs_attention
            else "🔧 Uploaded Quote Column Mapping (Auto-Detected — Click to Adjust)"
        )
        all_valid = True
        with st.expander(exp_label, expanded=needs_attention):
            for idx, qf in enumerate(excel_quote_files):
                sup_name = clean_supplier_name(qf.name)
                if sup_name in supplier_dfs:
                    sup_name = f"{sup_name} (Uploaded {idx + 1})"
                st.markdown(f"#### Uploaded Supplier Quote: {sup_name} — `{qf.name}`")
                q_df, q_ok, _ = render_smart_file_mapper(qf, role="quote", key_prefix=f"demo_q_{idx}_{qf.name}")
                if not q_ok:
                    all_valid = False
                else:
                    supplier_dfs[sup_name] = q_df
        if not all_valid:
            st.warning("Please map the required columns marked with `*` above.")
            st.stop()

    for idx, qf in enumerate(pdf_quote_files):
        sup_name = clean_supplier_name(qf.name)
        if sup_name in supplier_dfs:
            sup_name = f"{sup_name} (PDF {idx + 1})"
        pdf_df, method, warns = extract_quote_from_pdf(qf, master_df=master_df)
        supplier_dfs[sup_name] = pdf_df
        pdf_info[sup_name] = {"filename": qf.name, "method": method, "warnings": warns}

    extra_count = len(excel_quote_files) + len(pdf_quote_files)
    if extra_count > 0:
        st.info(f"Demo Mode active ({currency_code}) + **{extra_count} uploaded quote(s)** added to comparison.")
    else:
        st.info(f"Demo Mode active — Loaded sample BOQ & 3 supplier quotes in **{currency_code}**.")

else:
    st.info("Upload your **Master BOQ** and **Supplier Quotes (Excel / CSV / PDF)** from the left sidebar to begin, or tick **Load Sample Data (Demo)** to test instantly.")
    st.stop()

if master_df is None or master_df.empty or not supplier_dfs:
    st.error("No valid BOQ items or supplier quotes found to compare.")
    st.stop()

# --- PDF Extraction Review & Live Edit ---
if pdf_info:
    with st.expander(f"📄 Review & Edit Auto-Extracted PDF Quotes ({len(pdf_info)} PDF uploaded)", expanded=True):
        st.caption("Verify auto-extracted unit rates from PDF quotations below. Any edit updates rankings, risk flags, and Excel export immediately.")
        for sup_name, meta_pdf in pdf_info.items():
            st.markdown(f"**{sup_name}** — File: `{meta_pdf['filename']}` | Extraction Method: `{meta_pdf['method']}`")
            for w in meta_pdf["warnings"]:
                st.warning(w)

            raw_pdf_df = supplier_dfs[sup_name].copy()
            if raw_pdf_df.empty:
                raw_pdf_df = pd.DataFrame({
                    "Item_Code": master_df["Item_Code"].astype(str),
                    "Quoted_Rate": [None] * len(master_df),
                })

            edited_df = st.data_editor(
                raw_pdf_df,
                num_rows="dynamic",
                use_container_width=True,
                key=f"pdf_editor_{sup_name}",
            )
            supplier_dfs[sup_name] = edited_df

# --- Commercial Terms Editor (Optional, included in Summary & Excel) ---
terms_rows = []
for sup in supplier_dfs.keys():
    d = default_terms_map.get(sup, {})
    terms_rows.append({
        "Supplier": sup,
        "Delivery": d.get("Delivery", ""),
        "Payment_Terms": d.get("Payment_Terms", ""),
        "Validity": d.get("Validity", ""),
        "Remarks": d.get("Remarks", ""),
    })
terms_df_init = pd.DataFrame(terms_rows)
terms_key = f"terms_{currency_code}_{'_'.join(sorted(supplier_dfs.keys()))}"

with st.expander("📝 Commercial Terms & Vendor Notes (Delivery, Payment, Validity — Optional)", expanded=False):
    st.caption("Add or edit each supplier's commercial terms below. These appear in the Vendor Summary and downloaded Excel Executive Summary.")
    edited_terms_df = st.data_editor(
        terms_df_init,
        disabled=["Supplier"],
        hide_index=True,
        use_container_width=True,
        key=terms_key,
    )

commercial_terms = {}
for _, tr in edited_terms_df.iterrows():
    commercial_terms[tr["Supplier"]] = {
        "Delivery": tr["Delivery"],
        "Payment_Terms": tr["Payment_Terms"],
        "Validity": tr["Validity"],
        "Remarks": tr["Remarks"],
    }

# --- Run Comparison Engine ---
result = compare_quotes(
    master_df,
    supplier_dfs,
    currency_code=currency_code,
    tax_override=tax_override,
    tax_label=tax_label,
    low_flag_pct=low_flag_pct,
    high_flag_pct=high_flag_pct,
    commercial_terms=commercial_terms,
)
comp_df = result["comparison_df"]
summary_df = result["vendor_summary_df"]
anomalies_df = result["anomalies_df"]
kpis = result["kpis"]
suppliers = result["supplier_names"]
meta = result["meta"]

sym = meta["currency_symbol"]
dec = meta["decimals"]
active_tax = meta["tax_label"]
money_fmt = f"{sym}{{:,.{dec}f}}"

# --- Top KPI Cards ---
c1, c2, c3, c4 = st.columns(4)
c1.metric(f"Estimated Budget (Incl. {active_tax})", format_money(kpis["est_total"], currency_code))
c2.metric(
    f"Overall L1: {kpis['overall_l1_vendor']}",
    format_money(kpis["overall_l1_total"], currency_code),
    delta=f"Saves {format_money(kpis['l1_savings_vs_est'], currency_code)}",
)
c3.metric(
    "Split-Order Best Total",
    format_money(kpis["split_order_total"], currency_code),
    delta=f"Saves {format_money(kpis['split_savings_vs_est'], currency_code)}",
)
c4.metric(
    "Extra Savings via Split Order",
    format_money(kpis["extra_split_savings"], currency_code),
    help="Additional savings achieved by awarding each line item to its individual L1 supplier instead of one single overall L1 vendor.",
)

# --- Risk Audit Status Banner ---
if kpis["high_severity_flags"] > 0:
    st.error(
        f"🚨 **Risk Audit Alert:** {kpis['total_flags']} anomaly flag(s) detected "
        f"(**{kpis['high_severity_flags']} High Risk** — abnormally low or missing quotes). "
        f"Review the **Risk & Anomaly Alerts** tab before releasing PO."
    )
elif kpis["total_flags"] > 0:
    st.warning(
        f"⚠️ **Pricing Review Notice:** {kpis['total_flags']} over-budget quote flag(s) detected. "
        f"Check the **Risk & Anomaly Alerts** tab for negotiation targets."
    )
else:
    st.success("✅ **Clean Audit:** All supplier quotes are complete and within normal budget thresholds (0 anomalies).")

# --- Download 4-Sheet Audit-Ready Excel ---
safe_proj = re.sub(r"[^A-Za-z0-9]+", "_", project_name).strip("_") or "Comparative_Statement"
excel_filename = f"{safe_proj}_{currency_code}.xlsx"
excel_bytes = generate_cs_excel(result, project_name=project_name, prepared_by=prepared_by)

st.download_button(
    label=f"📥 Download 4-Sheet Comparative Statement ({currency_code} Excel)",
    data=excel_bytes,
    file_name=excel_filename,
    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
    type="primary",
)

st.divider()

# --- Tabs ---
flag_badge = f" ({kpis['total_flags']})" if kpis["total_flags"] > 0 else " (0)"
tab1, tab2, tab3, tab4 = st.tabs([
    "🏆 Vendor Ranking & Commercials",
    "📋 Item-wise Comparative Statement",
    "📦 Split-Order PO Breakdown",
    f"🚨 Risk & Anomaly Alerts{flag_badge}",
])

with tab1:
    st.subheader(f"Vendor Ranking & Commercial Summary (Incl. {active_tax})")
    display_sum = summary_df.drop(columns=["Is_Complete"]).rename(columns={
        "Items_Quoted": "Items Quoted",
        "Red_Flags": "Risk Flags",
        "Basic_Total": "Basic Total",
        "Tax_Total": f"{active_tax} Total",
        "Grand_Total": "Grand Total",
        "Variance_vs_Est": "Variance vs Est.",
        "Variance_Pct": "Variance %",
        "Payment_Terms": "Payment Terms",
    })

    st.dataframe(
        display_sum.style.format({
            "Basic Total": money_fmt,
            f"{active_tax} Total": money_fmt,
            "Grand Total": money_fmt,
            "Variance vs Est.": money_fmt,
            "Variance %": "{:+.2f}%",
        }),
        use_container_width=True,
        hide_index=True,
    )

    st.subheader(f"Total Quote Comparison ({currency_code}, Incl. {active_tax})")
    chart_rows = [{"Option": "Estimated Budget", f"Total ({currency_code})": kpis["est_total"]}]
    for _, r in summary_df.iterrows():
        chart_rows.append({"Option": f"{r['Rank']} - {r['Supplier']}", f"Total ({currency_code})": r["Grand_Total"]})
    chart_rows.append({"Option": "Split-Order Best", f"Total ({currency_code})": kpis["split_order_total"]})
    chart_df = pd.DataFrame(chart_rows).set_index("Option")
    st.bar_chart(chart_df)

with tab2:
    st.subheader("Detailed Item-wise Comparison")
    cols_to_show = ["Item_Code", "Description", "Unit", "Qty", "Estimated_Rate", "Tax_Percent", "Est_Total"]
    rename_map = {
        "Item_Code": "Item Code",
        "Estimated_Rate": "Est. Rate",
        "Tax_Percent": f"{active_tax} %",
        "Est_Total": "Est. Total",
        "L1_Supplier": "L1 Supplier",
        "L1_Rate": "L1 Rate",
        "L1_Total": "L1 Total",
        "Savings_vs_Est": "Savings vs Est.",
    }
    for sup in suppliers:
        cols_to_show.extend([f"{sup}__Rate", f"{sup}__Total"])
        rename_map[f"{sup}__Rate"] = f"{sup} (Rate)"
        rename_map[f"{sup}__Total"] = f"{sup} (Total)"

    cols_to_show.extend(["L1_Supplier", "L1_Rate", "L1_Total", "Savings_vs_Est"])
    display_cs = comp_df[cols_to_show].rename(columns=rename_map)

    currency_cols = [c for c in display_cs.columns if any(k in c for k in ["Rate", "Total", "Savings"])]
    for c in currency_cols + ["Qty", f"{active_tax} %"]:
        display_cs[c] = pd.to_numeric(display_cs[c], errors="coerce")

    format_dict = {c: money_fmt for c in currency_cols}
    format_dict["Qty"] = "{:,.2f}"
    format_dict[f"{active_tax} %"] = "{:.1f}%"

    st.dataframe(
        display_cs.style.format(format_dict, na_rep="Not Quoted"),
        use_container_width=True,
        hide_index=True,
    )

with tab3:
    st.subheader("Vendor-wise Split-Order PO Allocation")
    st.caption("Awarding each line item to its individual L1 supplier produces the following Purchase Order breakdown:")

    valid_l1 = comp_df[comp_df["L1_Supplier"] != "Not Quoted"]
    if valid_l1.empty:
        st.warning("No valid quoted items found for PO allocation.")
    else:
        for sup, grp in valid_l1.groupby("L1_Supplier"):
            sup_po_total = grp["L1_Total"].sum()
            with st.expander(f"🏢 {sup} — {len(grp)} Items | PO Value: {format_money(sup_po_total, currency_code)}", expanded=True):
                po_view = grp[["Item_Code", "Description", "Unit", "Qty", "L1_Rate", "Tax_Percent", "L1_Total"]].copy()
                po_view.columns = ["Item Code", "Description", "Unit", "Qty", "Unit Rate", f"{active_tax} %", f"Total (Incl. {active_tax})"]
                for c in ["Qty", "Unit Rate", f"{active_tax} %", f"Total (Incl. {active_tax})"]:
                    po_view[c] = pd.to_numeric(po_view[c], errors="coerce")
                st.dataframe(
                    po_view.style.format({
                        "Qty": "{:,.2f}",
                        "Unit Rate": money_fmt,
                        f"{active_tax} %": "{:.1f}%",
                        f"Total (Incl. {active_tax})": money_fmt,
                    }),
                    use_container_width=True,
                    hide_index=True,
                )

with tab4:
    st.subheader("Pricing Anomalies, Missing Quotes & Risk Audit")
    st.caption(
        f"Active Thresholds: Abnormally Low <= {low_flag_pct:g}% vs Estimate  |  "
        f"Over-Budget >= +{high_flag_pct:g}% vs Estimate  |  Not Quoted items flagged as High Risk."
    )

    if anomalies_df.empty:
        st.success("No anomalies found — all supplier quotations are complete and within acceptable variance limits.")
    else:
        risk_view = anomalies_df.rename(columns={
            "Flag_Type": "Flag Type",
            "Item_Code": "Item Code",
            "Est_Rate": "Est. Rate",
            "Quoted_Rate": "Quoted Rate",
            "Deviation_Pct": "Deviation %",
            "Recommended_Action": "Recommended Action",
        }).copy()

        for c in ["Est. Rate", "Quoted Rate", "Deviation %"]:
            risk_view[c] = pd.to_numeric(risk_view[c], errors="coerce")

        st.dataframe(
            risk_view.style.format(
                {
                    "Est. Rate": money_fmt,
                    "Quoted Rate": money_fmt,
                    "Deviation %": "{:+.2f}%",
                },
                na_rep="Not Quoted",
            ),
            use_container_width=True,
            hide_index=True,
        )