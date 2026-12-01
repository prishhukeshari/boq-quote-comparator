import io
from datetime import datetime
import pandas as pd
import xlsxwriter


def generate_cs_excel(
    result: dict,
    project_name: str = "BOQ & Supplier Quote Comparative Statement",
    prepared_by: str = "",
) -> bytes:
    """
    compare_quotes() ke output ko 4-sheet formatted Excel (.xlsx) bytes mein convert karta hai:
    1. Executive Summary (with Commercial Terms & Risk KPI)
    2. Comparative Statement (with L1 Green + Risk Red/Amber highlights)
    3. Split-Order PO Breakdown
    4. Risk & Anomaly Audit
    """
    comp_df = result["comparison_df"]
    summary_df = result["vendor_summary_df"]
    anomalies_df = result.get("anomalies_df", pd.DataFrame())
    kpis = result["kpis"]
    suppliers = result["supplier_names"]
    meta = result["meta"]

    excel_curr = meta["excel_fmt"]
    tax_label = meta["tax_label"]
    currency_code = meta["currency_code"]
    low_flag_pct = meta.get("low_flag_pct", -25.0)
    high_flag_pct = meta.get("high_flag_pct", 20.0)

    gen_date = datetime.now().strftime("%d %b %Y, %I:%M %p")
    subtitle_text = f"Currency: {currency_code}  |  Tax Basis: {tax_label}  |  Generated: {gen_date}"
    if prepared_by.strip():
        subtitle_text = f"Prepared for/by: {prepared_by.strip()}  |  {subtitle_text}"

    output = io.BytesIO()
    workbook = xlsxwriter.Workbook(output, {"in_memory": True, "nan_inf_to_errors": True})

    # --- Reusable Styles ---
    title_fmt = workbook.add_format({
        "bold": True, "font_size": 14, "font_color": "#FFFFFF",
        "bg_color": "#1F4E78", "align": "left", "valign": "vcenter", "indent": 1
    })
    subtitle_fmt = workbook.add_format({
        "italic": True, "font_size": 9, "font_color": "#E9EDF4",
        "bg_color": "#2F5597", "align": "left", "valign": "vcenter", "indent": 1
    })
    section_fmt = workbook.add_format({
        "bold": True, "font_size": 11, "font_color": "#1F4E78",
        "bottom": 2, "bottom_color": "#1F4E78", "valign": "vcenter"
    })
    group_hdr_fmt = workbook.add_format({
        "bold": True, "font_size": 10, "font_color": "#FFFFFF",
        "bg_color": "#2F5597", "align": "center", "valign": "vcenter", "border": 1
    })
    group_hdr_alt_fmt = workbook.add_format({
        "bold": True, "font_size": 10, "font_color": "#FFFFFF",
        "bg_color": "#3B3838", "align": "center", "valign": "vcenter", "border": 1
    })
    col_hdr_fmt = workbook.add_format({
        "bold": True, "font_size": 10, "font_color": "#1F4E78",
        "bg_color": "#D9E1F2", "align": "center", "valign": "vcenter",
        "border": 1, "text_wrap": True
    })
    text_fmt = workbook.add_format({"border": 1, "valign": "vcenter", "text_wrap": True})
    center_fmt = workbook.add_format({"border": 1, "align": "center", "valign": "vcenter"})
    num_fmt = workbook.add_format({"border": 1, "num_format": "#,##0.##", "valign": "vcenter"})
    curr_fmt = workbook.add_format({"border": 1, "num_format": excel_curr, "valign": "vcenter"})
    pct_fmt = workbook.add_format({"border": 1, "num_format": "0.00%", "align": "center", "valign": "vcenter"})
    var_pct_fmt = workbook.add_format({"border": 1, "num_format": "+0.00%;-0.00%;0.00%", "align": "center", "valign": "vcenter"})

    # Highlight styles (L1 Green, High Risk Red, Medium Risk Amber)
    l1_curr_fmt = workbook.add_format({
        "border": 1, "num_format": excel_curr, "bold": True,
        "bg_color": "#E2EFDA", "font_color": "#274E13", "valign": "vcenter"
    })
    l1_text_fmt = workbook.add_format({
        "border": 1, "bold": True, "bg_color": "#E2EFDA",
        "font_color": "#274E13", "align": "center", "valign": "vcenter"
    })
    high_risk_curr_fmt = workbook.add_format({
        "border": 1, "num_format": excel_curr, "bold": True,
        "bg_color": "#FFC7CE", "font_color": "#9C0006", "valign": "vcenter"
    })
    high_risk_text_fmt = workbook.add_format({
        "border": 1, "bold": True, "bg_color": "#FFC7CE",
        "font_color": "#9C0006", "align": "center", "valign": "vcenter"
    })
    med_risk_curr_fmt = workbook.add_format({
        "border": 1, "num_format": excel_curr, "bold": True,
        "bg_color": "#FFEB9C", "font_color": "#9C6500", "valign": "vcenter"
    })
    med_risk_text_fmt = workbook.add_format({
        "border": 1, "bold": True, "bg_color": "#FFEB9C",
        "font_color": "#9C6500", "align": "center", "valign": "vcenter"
    })
    nq_fmt = workbook.add_format({
        "border": 1, "align": "center", "valign": "vcenter",
        "bg_color": "#F2F2F2", "font_color": "#7F7F7F", "italic": True
    })
    total_label_fmt = workbook.add_format({
        "bold": True, "border": 1, "top": 2, "bg_color": "#D9E1F2",
        "align": "right", "valign": "vcenter"
    })
    total_curr_fmt = workbook.add_format({
        "bold": True, "border": 1, "top": 2, "bg_color": "#D9E1F2",
        "num_format": excel_curr, "valign": "vcenter"
    })
    kpi_label_fmt = workbook.add_format({
        "bold": True, "border": 1, "bg_color": "#F2F4F8", "valign": "vcenter"
    })
    kpi_val_fmt = workbook.add_format({
        "bold": True, "border": 1, "num_format": excel_curr, "font_size": 11, "valign": "vcenter"
    })
    kpi_text_fmt = workbook.add_format({
        "bold": True, "border": 1, "font_size": 11, "font_color": "#274E13",
        "bg_color": "#E2EFDA", "valign": "vcenter"
    })
    po_vendor_hdr_fmt = workbook.add_format({
        "bold": True, "font_size": 11, "font_color": "#FFFFFF",
        "bg_color": "#274E13", "align": "left", "valign": "vcenter", "indent": 1, "border": 1
    })
    note_fmt = workbook.add_format({
        "italic": True, "font_size": 9, "font_color": "#595959", "valign": "vcenter"
    })

    # ==========================================================
    # SHEET 1: EXECUTIVE SUMMARY
    # ==========================================================
    ws_sum = workbook.add_worksheet("Executive Summary")
    ws_sum.hide_gridlines(2)
    ws_sum.set_row(0, 30)
    ws_sum.set_row(1, 20)
    ws_sum.merge_range("A1:M1", project_name.upper(), title_fmt)
    ws_sum.merge_range("A2:M2", subtitle_text, subtitle_fmt)

    # KPI Section
    ws_sum.set_row(3, 22)
    ws_sum.merge_range("A4:D4", "Key Procurement & Risk Insights", section_fmt)

    total_flags = kpis.get("total_flags", 0)
    high_flags = kpis.get("high_severity_flags", 0)
    flag_summary_text = (
        f"{total_flags} Alert(s) ({high_flags} High Risk)"
        if total_flags > 0
        else "0 Alerts (Clean)"
    )
    flag_kpi_fmt = high_risk_text_fmt if high_flags > 0 else (med_risk_text_fmt if total_flags > 0 else l1_text_fmt)

    kpi_rows = [
        ("Total BOQ Line Items", kpis["total_items"], center_fmt),
        ("Total Suppliers Evaluated", kpis["total_suppliers"], center_fmt),
        (f"Estimated Budget (Incl. {tax_label})", kpis["est_total"], kpi_val_fmt),
        ("Overall L1 Supplier", kpis["overall_l1_vendor"], kpi_text_fmt),
        (f"Overall L1 Grand Total (Incl. {tax_label})", kpis["overall_l1_total"], kpi_val_fmt),
        ("Savings vs Estimate (Overall L1)", kpis["l1_savings_vs_est"], l1_curr_fmt),
        ("Best Possible Split-Order Total", kpis["split_order_total"], kpi_val_fmt),
        ("Extra Savings via Split Order", kpis["extra_split_savings"], l1_curr_fmt),
        ("Pricing & Scope Risk Alerts", flag_summary_text, flag_kpi_fmt),
    ]

    for i, (label, val, fmt) in enumerate(kpi_rows, start=4):
        ws_sum.set_row(i, 22)
        ws_sum.merge_range(i, 0, i, 1, label, kpi_label_fmt)
        ws_sum.merge_range(i, 2, i, 3, val, fmt)

    # Vendor Ranking & Commercial Terms Table
    start_row = 15
    ws_sum.set_row(start_row, 22)
    ws_sum.merge_range(start_row, 0, start_row, 12, f"Vendor Ranking & Commercial Terms (Incl. {tax_label})", section_fmt)
    headers = [
        "Rank", "Supplier Name", "Items Quoted", "Risk Flags", "Basic Total",
        f"{tax_label} Total", "Grand Total", "Variance vs Est.", "Variance %",
        "Delivery", "Payment Terms", "Validity", "Remarks"
    ]
    ws_sum.set_row(start_row + 1, 28)
    for col_idx, h in enumerate(headers):
        ws_sum.write(start_row + 1, col_idx, h, col_hdr_fmt)

    for r_idx, row in summary_df.iterrows():
        excel_row = start_row + 2 + r_idx
        ws_sum.set_row(excel_row, 22)
        is_l1 = (row["Rank"] == "L1")
        r_flags = int(row.get("Red_Flags", 0))

        ws_sum.write(excel_row, 0, row["Rank"], l1_text_fmt if is_l1 else center_fmt)
        ws_sum.write(excel_row, 1, row["Supplier"], l1_text_fmt if is_l1 else text_fmt)
        ws_sum.write(excel_row, 2, row["Items_Quoted"], center_fmt)
        ws_sum.write(excel_row, 3, r_flags, high_risk_text_fmt if r_flags > 0 else l1_text_fmt)
        ws_sum.write(excel_row, 4, row["Basic_Total"], l1_curr_fmt if is_l1 else curr_fmt)
        ws_sum.write(excel_row, 5, row["Tax_Total"], l1_curr_fmt if is_l1 else curr_fmt)
        ws_sum.write(excel_row, 6, row["Grand_Total"], l1_curr_fmt if is_l1 else curr_fmt)
        ws_sum.write(excel_row, 7, row["Variance_vs_Est"], curr_fmt)
        ws_sum.write(excel_row, 8, row["Variance_Pct"] / 100.0, var_pct_fmt)
        ws_sum.write(excel_row, 9, row.get("Delivery", "-"), center_fmt)
        ws_sum.write(excel_row, 10, row.get("Payment_Terms", "-"), center_fmt)
        ws_sum.write(excel_row, 11, row.get("Validity", "-"), center_fmt)
        ws_sum.write(excel_row, 12, row.get("Remarks", "-"), text_fmt)

    sum_col_widths = [8, 28, 13, 11, 18, 16, 18, 18, 12, 16, 20, 14, 26]
    for i, w in enumerate(sum_col_widths):
        ws_sum.set_column(i, i, w)

    # ==========================================================
    # SHEET 2: ITEM-WISE COMPARATIVE STATEMENT (CS)
    # ==========================================================
    ws_cs = workbook.add_worksheet("Comparative Statement")
    ws_cs.hide_gridlines(2)
    ws_cs.freeze_panes(5, 4)

    total_cols = 7 + (len(suppliers) * 2) + 4
    ws_cs.set_row(0, 30)
    ws_cs.set_row(1, 20)
    ws_cs.set_row(2, 20)
    ws_cs.merge_range(0, 0, 0, total_cols - 1, f"{project_name.upper()} — DETAILED CS", title_fmt)
    ws_cs.merge_range(1, 0, 1, total_cols - 1, subtitle_text, subtitle_fmt)

    # Color Legend Row (Row 2)
    ws_cs.merge_range(2, 0, 2, 2, "GREEN = Item-wise L1 (Lowest)", l1_text_fmt)
    ws_cs.merge_range(2, 3, 2, 5, f"RED = Abnormally Low (<= {low_flag_pct:g}%)", high_risk_text_fmt)
    ws_cs.merge_range(2, 6, 2, 8, f"AMBER = Over-Budget (>= +{high_flag_pct:g}%)", med_risk_text_fmt)

    # Group Headers
    ws_cs.set_row(3, 22)
    ws_cs.set_row(4, 28)
    ws_cs.merge_range(3, 0, 3, 3, "BOQ Details", group_hdr_fmt)
    ws_cs.merge_range(3, 4, 3, 6, "Internal Estimate", group_hdr_alt_fmt)

    base_subheaders = [
        "Item Code", "Description", "Unit", "Qty",
        "Est. Rate", f"{tax_label} %", f"Est. Total\n(Incl. {tax_label})"
    ]
    for col_idx, text in enumerate(base_subheaders):
        ws_cs.write(4, col_idx, text, col_hdr_fmt)

    col_cursor = 7
    supplier_col_map = {}
    for idx, sup in enumerate(suppliers):
        hdr_style = group_hdr_fmt if idx % 2 == 0 else group_hdr_alt_fmt
        ws_cs.merge_range(3, col_cursor, 3, col_cursor + 1, sup, hdr_style)
        ws_cs.write(4, col_cursor, "Quoted Rate", col_hdr_fmt)
        ws_cs.write(4, col_cursor + 1, f"Total\n(Incl. {tax_label})", col_hdr_fmt)
        supplier_col_map[sup] = (col_cursor, col_cursor + 1)
        col_cursor += 2

    l1_start_col = col_cursor
    ws_cs.merge_range(3, l1_start_col, 3, l1_start_col + 3, "L1 Award Recommendation", group_hdr_fmt)
    l1_headers = ["L1 Supplier", "L1 Rate", f"L1 Total\n(Incl. {tax_label})", "Savings vs Est."]
    for i, h in enumerate(l1_headers):
        ws_cs.write(4, l1_start_col + i, h, col_hdr_fmt)

    # Data Rows
    data_start_row = 5
    for r_idx, row in comp_df.iterrows():
        er = data_start_row + r_idx
        ws_cs.set_row(er, 22)

        est_rate = float(row["Estimated_Rate"]) if pd.notna(row["Estimated_Rate"]) else 0.0
        ws_cs.write(er, 0, row["Item_Code"], center_fmt)
        ws_cs.write(er, 1, row["Description"], text_fmt)
        ws_cs.write(er, 2, row["Unit"], center_fmt)
        ws_cs.write(er, 3, row["Qty"], num_fmt)
        ws_cs.write(er, 4, est_rate, curr_fmt)
        ws_cs.write(er, 5, row["Tax_Percent"] / 100.0, pct_fmt)
        ws_cs.write(er, 6, row["Est_Total"], curr_fmt)

        best_sup = row["L1_Supplier"]
        for sup in suppliers:
            r_col, t_col = supplier_col_map[sup]
            rate_val = row[f"{sup}__Rate"]
            tot_val = row[f"{sup}__Total"]

            if pd.isna(rate_val):
                ws_cs.write(er, r_col, "Not Quoted", nq_fmt)
                ws_cs.write(er, t_col, "-", nq_fmt)
            else:
                dev_pct = ((float(rate_val) - est_rate) / est_rate * 100.0) if est_rate > 0 else 0.0
                if est_rate > 0 and dev_pct <= low_flag_pct:
                    cell_fmt = high_risk_curr_fmt
                elif sup == best_sup:
                    cell_fmt = l1_curr_fmt
                elif est_rate > 0 and dev_pct >= high_flag_pct:
                    cell_fmt = med_risk_curr_fmt
                else:
                    cell_fmt = curr_fmt

                ws_cs.write(er, r_col, rate_val, cell_fmt)
                ws_cs.write(er, t_col, tot_val, cell_fmt)

        ws_cs.write(er, l1_start_col, best_sup, l1_text_fmt if best_sup != "Not Quoted" else nq_fmt)
        if pd.isna(row["L1_Rate"]):
            ws_cs.write(er, l1_start_col + 1, "-", nq_fmt)
        else:
            ws_cs.write(er, l1_start_col + 1, row["L1_Rate"], l1_curr_fmt)
        ws_cs.write(er, l1_start_col + 2, row["L1_Total"], l1_curr_fmt)
        ws_cs.write(er, l1_start_col + 3, row["Savings_vs_Est"], curr_fmt)

    # Grand Total Row
    tot_row = data_start_row + len(comp_df)
    ws_cs.set_row(tot_row, 26)
    ws_cs.merge_range(tot_row, 0, tot_row, 5, f"GRAND TOTAL (INCL. {tax_label.upper()})", total_label_fmt)
    ws_cs.write(tot_row, 6, float(comp_df["Est_Total"].sum()), total_curr_fmt)

    for sup in suppliers:
        r_col, t_col = supplier_col_map[sup]
        ws_cs.write(tot_row, r_col, "", total_label_fmt)
        ws_cs.write(tot_row, t_col, float(comp_df[f"{sup}__Total"].sum(skipna=True)), total_curr_fmt)

    ws_cs.write(tot_row, l1_start_col, "Split Order Total", total_label_fmt)
    ws_cs.write(tot_row, l1_start_col + 1, "", total_label_fmt)
    ws_cs.write(tot_row, l1_start_col + 2, float(comp_df["L1_Total"].sum()), total_curr_fmt)
    ws_cs.write(tot_row, l1_start_col + 3, float(comp_df["Savings_vs_Est"].sum()), total_curr_fmt)

    ws_cs.set_column(0, 0, 12)
    ws_cs.set_column(1, 1, 34)
    ws_cs.set_column(2, 2, 10)
    ws_cs.set_column(3, 3, 10)
    ws_cs.set_column(4, 4, 17)
    ws_cs.set_column(5, 5, 10)
    ws_cs.set_column(6, 6, 20)
    for col in range(7, l1_start_col):
        ws_cs.set_column(col, col, 18)
    ws_cs.set_column(l1_start_col, l1_start_col, 24)
    ws_cs.set_column(l1_start_col + 1, l1_start_col + 3, 19)

    # ==========================================================
    # SHEET 3: SPLIT-ORDER PO BREAKDOWN
    # ==========================================================
    ws_po = workbook.add_worksheet("Split-Order PO Breakdown")
    ws_po.hide_gridlines(2)
    ws_po.set_row(0, 30)
    ws_po.set_row(1, 20)
    ws_po.merge_range("A1:G1", "VENDOR-WISE SPLIT ORDER PO ALLOCATION (L1 ITEMS)", title_fmt)
    ws_po.merge_range("A2:G2", subtitle_text, subtitle_fmt)

    po_headers = ["Item Code", "Description", "Unit", "Qty", "L1 Unit Rate", f"{tax_label} %", f"PO Line Total (Incl. {tax_label})"]
    cur_row = 3
    valid_l1 = comp_df[comp_df["L1_Supplier"] != "Not Quoted"]

    if valid_l1.empty:
        ws_po.write(cur_row, 0, "No valid L1 quotes available for PO allocation.", text_fmt)
    else:
        for sup, grp in valid_l1.groupby("L1_Supplier"):
            sup_total = float(grp["L1_Total"].sum())
            ws_po.set_row(cur_row, 24)
            ws_po.merge_range(cur_row, 0, cur_row, 6, f"VENDOR: {sup}  ({len(grp)} Items Awarded)", po_vendor_hdr_fmt)
            cur_row += 1

            ws_po.set_row(cur_row, 24)
            for c_idx, h in enumerate(po_headers):
                ws_po.write(cur_row, c_idx, h, col_hdr_fmt)
            cur_row += 1

            for _, item in grp.iterrows():
                ws_po.set_row(cur_row, 22)
                ws_po.write(cur_row, 0, item["Item_Code"], center_fmt)
                ws_po.write(cur_row, 1, item["Description"], text_fmt)
                ws_po.write(cur_row, 2, item["Unit"], center_fmt)
                ws_po.write(cur_row, 3, item["Qty"], num_fmt)
                ws_po.write(cur_row, 4, item["L1_Rate"], curr_fmt)
                ws_po.write(cur_row, 5, item["Tax_Percent"] / 100.0, pct_fmt)
                ws_po.write(cur_row, 6, item["L1_Total"], l1_curr_fmt)
                cur_row += 1

            ws_po.set_row(cur_row, 24)
            ws_po.merge_range(cur_row, 0, cur_row, 5, f"SUBTOTAL PO VALUE — {sup}", total_label_fmt)
            ws_po.write(cur_row, 6, sup_total, total_curr_fmt)
            cur_row += 2

        ws_po.set_row(cur_row, 26)
        ws_po.merge_range(cur_row, 0, cur_row, 5, f"COMBINED SPLIT-ORDER GRAND TOTAL (INCL. {tax_label.upper()})", total_label_fmt)
        ws_po.write(cur_row, 6, float(valid_l1["L1_Total"].sum()), total_curr_fmt)

    po_widths = [12, 36, 10, 10, 18, 12, 24]
    for i, w in enumerate(po_widths):
        ws_po.set_column(i, i, w)

    # ==========================================================
    # SHEET 4: RISK & ANOMALY AUDIT
    # ==========================================================
    ws_risk = workbook.add_worksheet("Risk & Anomaly Audit")
    ws_risk.hide_gridlines(2)
    ws_risk.set_row(0, 30)
    ws_risk.set_row(1, 20)
    ws_risk.merge_range("A1:I1", "PRICING ANOMALIES, MISSING QUOTES & RISK AUDIT", title_fmt)
    ws_risk.merge_range("A2:I2", subtitle_text, subtitle_fmt)

    ws_risk.set_row(3, 20)
    ws_risk.merge_range(
        "A4:I4",
        f"Audit Thresholds: Abnormally Low <= {low_flag_pct:g}% vs Estimate  |  Over-Budget >= +{high_flag_pct:g}% vs Estimate  |  Missing / Not Quoted Items Flagged as High Risk",
        note_fmt,
    )

    if anomalies_df is None or anomalies_df.empty:
        ws_risk.set_row(5, 28)
        ws_risk.merge_range(
            "A6:I6",
            "CLEAN AUDIT: All supplier quotes are complete and within normal budget thresholds (0 anomalies detected).",
            l1_text_fmt,
        )
    else:
        risk_headers = [
            "Severity", "Flag Type", "Item Code", "Description", "Supplier",
            "Est. Rate", "Quoted Rate", "Deviation %", "Recommended Action"
        ]
        ws_risk.set_row(4, 26)
        for c_idx, h in enumerate(risk_headers):
            ws_risk.write(4, c_idx, h, col_hdr_fmt)

        for r_idx, row in anomalies_df.iterrows():
            er = 5 + r_idx
            ws_risk.set_row(er, 24)
            is_high = (row["Severity"] == "High")
            badge_fmt = high_risk_text_fmt if is_high else med_risk_text_fmt

            ws_risk.write(er, 0, row["Severity"], badge_fmt)
            ws_risk.write(er, 1, row["Flag_Type"], badge_fmt)
            ws_risk.write(er, 2, row["Item_Code"], center_fmt)
            ws_risk.write(er, 3, row["Description"], text_fmt)
            ws_risk.write(er, 4, row["Supplier"], text_fmt)
            ws_risk.write(er, 5, row["Est_Rate"], curr_fmt)

            if pd.isna(row["Quoted_Rate"]):
                ws_risk.write(er, 6, "Not Quoted", nq_fmt)
            else:
                ws_risk.write(er, 6, row["Quoted_Rate"], high_risk_curr_fmt if is_high else med_risk_curr_fmt)

            if pd.isna(row["Deviation_Pct"]):
                ws_risk.write(er, 7, "-", nq_fmt)
            else:
                ws_risk.write(er, 7, float(row["Deviation_Pct"]) / 100.0, var_pct_fmt)

            ws_risk.write(er, 8, row["Recommended_Action"], text_fmt)

    risk_widths = [12, 18, 12, 32, 26, 16, 16, 14, 42]
    for i, w in enumerate(risk_widths):
        ws_risk.set_column(i, i, w)

    workbook.close()
    output.seek(0)
    return output.getvalue()