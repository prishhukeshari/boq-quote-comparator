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
    """Currency ke hisaab se realistic client-ready demo BOQ aur 3 supplier quotes return karta hai."""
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
            "Bharat Build Supply":  [58500, 41, 595, 4350, 110],
            "Apex Industrial Mart": [56800, 46, 610, 3950, 120],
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
            "Al-Ahmadi Trading Co":   [12.100, 4.400, 46.500, 19.100, 410.000],
            "Gulf Industrial Supply": [12.750, 3.950, 49.000, 17.850, 425.000],
            "Kuwait Prime MEP LLC":   [11.900, 4.300, 45.250, 18.900, 405.000],
        }
        tax_pct = CURRENCIES[currency_code]["default_tax"]

    s_dfs = {}
    for sup, rates in rates_map.items():
        df = m_df[["Item_Code", "Description", "Unit", "Qty"]].copy()
        df["Quoted_Rate"] = rates
        df["Tax_Percent"] = tax_pct
        s_dfs[sup] = df
    return m_df, s_dfs


def _pick_col(label: str, columns: list, default_col, key: str):
    """Dropdown selector with '-- Not Mapped --' option."""
    options = ["-- Not Mapped --"] + columns
    idx = (columns.index(default_col) + 1) if (default_col in columns) else 0
    choice = st.selectbox(label, options=options, index=idx, key=key)
    return None if choice == "-- Not Mapped --" else choice


def render_smart_file_mapper(uploaded_file, role: str, key_prefix: str):
    """
    Excel/CSV file ke liye sheet selection, header row override aur column mapping UI render karta hai.
    Returns: (clean_df, is_valid, missing_fields)
    """
    sheets = get_sheet_names(uploaded_file)
    selected_sheet = None
    if len(sheets) > 1:
        selected_sheet = st.selectbox(
            "Select Sheet",
            options=sheets,
            index=0,
            key=f"{key_prefix}_sheet",
        )
    elif len(sheets) == 1:
        selected_sheet = sheets[0]

    # Auto-detect header row first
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
    """Quick pre-check: kya kisi file mein required column auto-detect nahi ho paya?"""
    try:
        raw_df, _, _ = smart_load_table(file_obj)
        auto_map = auto_detect_mapping(list(raw_df.columns), role=role)
        req = ("Item_Code", "Qty", "Estimated_Rate") if role == "boq" else ("Item_Code", "Quoted_Rate")
        return any(not auto_map.get(k) for k in req)
    except Exception:
        return True


# --- Header ---
st.title("📊 Automated BOQ & Supplier Quote Comparator")
st.caption("Upload any Master BOQ and supplier quotations (Excel, CSV, or PDF) — messy headers and custom column names are auto-mapped for instant L1/L2/L3 rankings and client-ready Excel CS.")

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
    st.caption("Tip: With Demo ticked, you can also upload a messy Excel or PDF quote above to compare it against the demo suppliers.")

    st.divider()
    st.header("4. Standard Templates")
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

    # Parse any uploaded PDF quotes against the mapped Master BOQ
    for idx, qf in enumerate(pdf_quote_files):
        sup_name = clean_supplier_name(qf.name)
        if sup_name in supplier_dfs:
            sup_name = f"{sup_name} (PDF {idx + 1})"
        pdf_df, method, warns = extract_quote_from_pdf(qf, master_df=master_df)
        supplier_dfs[sup_name] = pdf_df
        pdf_info[sup_name] = {"filename": qf.name, "method": method, "warnings": warns}

elif use_demo:
    master_df, supplier_dfs = get_demo_data(currency_code)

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
        st.caption("Verify auto-extracted unit rates from PDF quotations below. Any edit you make updates rankings and the Excel export immediately.")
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

# --- Run Comparison Engine ---
result = compare_quotes(
    master_df,
    supplier_dfs,
    currency_code=currency_code,
    tax_override=tax_override,
    tax_label=tax_label,
)
comp_df = result["comparison_df"]
summary_df = result["vendor_summary_df"]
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

# --- Download 3-Sheet Client-Ready Excel ---
safe_proj = re.sub(r"[^A-Za-z0-9]+", "_", project_name).strip("_") or "Comparative_Statement"
excel_filename = f"{safe_proj}_{currency_code}.xlsx"
excel_bytes = generate_cs_excel(result, project_name=project_name, prepared_by=prepared_by)

st.download_button(
    label=f"📥 Download 3-Sheet Comparative Statement ({currency_code} Excel)",
    data=excel_bytes,
    file_name=excel_filename,
    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
    type="primary",
)

st.divider()

# --- Tabs ---
tab1, tab2, tab3 = st.tabs([
    "🏆 Vendor Ranking & Chart",
    "📋 Item-wise Comparative Statement",
    "📦 Split-Order PO Breakdown",
])

with tab1:
    st.subheader(f"Vendor Ranking Summary (Incl. {active_tax})")
    display_sum = summary_df.drop(columns=["Is_Complete"]).rename(columns={
        "Items_Quoted": "Items Quoted",
        "Basic_Total": "Basic Total",
        "Tax_Total": f"{active_tax} Total",
        "Grand_Total": "Grand Total",
        "Variance_vs_Est": "Variance vs Est.",
        "Variance_Pct": "Variance %",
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