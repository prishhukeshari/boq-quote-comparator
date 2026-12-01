import io
import os
import glob
from datetime import datetime
import pandas as pd
import xlsxwriter
from engine import load_file, compare_quotes


def generate_cs_excel(
    result: dict,
    project_name: str = "BOQ & Supplier Quote Comparative Statement",
    prepared_by: str = "",
) -> bytes:
    """
    compare_quotes() ke output ko 3-sheet formatted Excel (.xlsx) bytes mein convert karta hai:
    1. Executive Summary
    2. Comparative Statement
    3. Split-Order PO Breakdown
    """
    comp_df = result["comparison_df"]
    summary_df = result["vendor_summary_df"]
    kpis = result["kpis"]
    suppliers = result["supplier_names"]
    meta = result["meta"]

    excel_curr = meta["excel_fmt"]
    tax_label = meta["tax_label"]
    currency_code = meta["currency_code"]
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
    text_fmt = workbook.add_format({"border": 1, "valign": "vcenter"})
    center_fmt = workbook.add_format({"border": 1, "align": "center", "valign": "vcenter"})
    num_fmt = workbook.add_format({"border": 1, "num_format": "#,##0.##", "valign": "vcenter"})
    curr_fmt = workbook.add_format({"border": 1, "num_format": excel_curr, "valign": "vcenter"})
    pct_fmt = workbook.add_format({"border": 1, "num_format": "0.00%", "align": "center", "valign": "vcenter"})
    var_pct_fmt = workbook.add_format({"border": 1, "num_format": "+0.00%;-0.00%;0.00%", "align": "center", "valign": "vcenter"})

    # Highlight styles
    l1_curr_fmt = workbook.add_format({
        "border": 1, "num_format": excel_curr, "bold": True,
        "bg_color": "#E2EFDA", "font_color": "#274E13", "valign": "vcenter"
    })
    l1_text_fmt = workbook.add_format({
        "border": 1, "bold": True, "bg_color": "#E2EFDA",
        "font_color": "#274E13", "align": "center", "valign": "vcenter"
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

    # ==========================================================
    # SHEET 1: EXECUTIVE SUMMARY
    # ==========================================================
    ws_sum = workbook.add_worksheet("Executive Summary")
    ws_sum.hide_gridlines(2)
    ws_sum.set_row(0, 30)
    ws_sum.set_row(1, 20)
    ws_sum.merge_range("A1:H1", project_name.upper(), title_fmt)
    ws_sum.merge_range("A2:H2", subtitle_text, subtitle_fmt)

    # KPI Section
    ws_sum.set_row(3, 22)
    ws_sum.merge_range("A4:D4", "Key Procurement Insights", section_fmt)

    kpi_rows = [
        ("Total BOQ Line Items", kpis["total_items"], center_fmt),
        ("Total Suppliers Evaluated", kpis["total_suppliers"], center_fmt),
        (f"Estimated Budget (Incl. {tax_label})", kpis["est_total"], kpi_val_fmt),
        ("Overall L1 Supplier", kpis["overall_l1_vendor"], kpi_text_fmt),
        (f"Overall L1 Grand Total (Incl. {tax_label})", kpis["overall_l1_total"], kpi_val_fmt),
        ("Savings vs Estimate (Overall L1)", kpis["l1_savings_vs_est"], l1_curr_fmt),
        ("Best Possible Split-Order Total", kpis["split_order_total"], kpi_val_fmt),
        ("Extra Savings via Split Order", kpis["extra_split_savings"], l1_curr_fmt),
    ]

    for i, (label, val, fmt) in enumerate(kpi_rows, start=4):
        ws_sum.set_row(i, 22)
        ws_sum.merge_range(i, 0, i, 1, label, kpi_label_fmt)
        ws_sum.merge_range(i, 2, i, 3, val, fmt)

    # Vendor Ranking Table
    start_row = 14
    ws_sum.set_row(start_row, 22)
    ws_sum.merge_range(start_row, 0, start_row, 7, f"Vendor Ranking Summary (Incl. {tax_label})", section_fmt)
    headers = [
        "Rank", "Supplier Name", "Items Quoted", "Basic Total",
        f"{tax_label} Total", "Grand Total", "Variance vs Est.", "Variance %"
    ]
    ws_sum.set_row(start_row + 1, 26)
    for col_idx, h in enumerate(headers):
        ws_sum.write(start_row + 1, col_idx, h, col_hdr_fmt)

    for r_idx, row in summary_df.iterrows():
        excel_row = start_row + 2 + r_idx
        ws_sum.set_row(excel_row, 22)
        is_l1 = (row["Rank"] == "L1")

        ws_sum.write(excel_row, 0, row["Rank"], l1_text_fmt if is_l1 else center_fmt)
        ws_sum.write(excel_row, 1, row["Supplier"], l1_text_fmt if is_l1 else text_fmt)
        ws_sum.write(excel_row, 2, row["Items_Quoted"], center_fmt)
        ws_sum.write(excel_row, 3, row["Basic_Total"], l1_curr_fmt if is_l1 else curr_fmt)
        ws_sum.write(excel_row, 4, row["Tax_Total"], l1_curr_fmt if is_l1 else curr_fmt)
        ws_sum.write(excel_row, 5, row["Grand_Total"], l1_curr_fmt if is_l1 else curr_fmt)
        ws_sum.write(excel_row, 6, row["Variance_vs_Est"], curr_fmt)
        ws_sum.write(excel_row, 7, row["Variance_Pct"] / 100.0, var_pct_fmt)

    sum_col_widths = [10, 30, 15, 20, 18, 20, 20, 14]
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
    ws_cs.merge_range(0, 0, 0, total_cols - 1, f"{project_name.upper()} — DETAILED CS", title_fmt)
    ws_cs.merge_range(1, 0, 1, total_cols - 1, subtitle_text, subtitle_fmt)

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

        ws_cs.write(er, 0, row["Item_Code"], center_fmt)
        ws_cs.write(er, 1, row["Description"], text_fmt)
        ws_cs.write(er, 2, row["Unit"], center_fmt)
        ws_cs.write(er, 3, row["Qty"], num_fmt)
        ws_cs.write(er, 4, row["Estimated_Rate"], curr_fmt)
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
                cell_fmt = l1_curr_fmt if sup == best_sup else curr_fmt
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
            cur_row += 2  # Blank spacing row before next vendor

        # Overall Split Order Grand Total
        ws_po.set_row(cur_row, 26)
        ws_po.merge_range(cur_row, 0, cur_row, 5, f"COMBINED SPLIT-ORDER GRAND TOTAL (INCL. {tax_label.upper()})", total_label_fmt)
        ws_po.write(cur_row, 6, float(valid_l1["L1_Total"].sum()), total_curr_fmt)

    po_widths = [12, 36, 10, 10, 18, 12, 24]
    for i, w in enumerate(po_widths):
        ws_po.set_column(i, i, w)

    workbook.close()
    output.seek(0)
    return output.getvalue()


# Local test block (KWD 3-decimal 3-sheet output test)
if __name__ == "__main__":
    master_df = load_file("sample_data/master_boq.xlsx")
    supplier_dfs = {}
    for path in sorted(glob.glob("sample_data/quote_*.xlsx")):
        filename = os.path.basename(path)
        sup_name = filename.replace("quote_", "").replace(".xlsx", "").replace("_", " ")
        supplier_dfs[sup_name] = load_file(path)

    result = compare_quotes(master_df, supplier_dfs, currency_code="KWD", tax_override=0.0)
    excel_bytes = generate_cs_excel(
        result,
        project_name="Al-Ahmadi MEP Supply Package — BOQ Evaluation",
        prepared_by="Procurement Desk",
    )

    out_path = "Comparative_Statement_KWD.xlsx"
    with open(out_path, "wb") as f:
        f.write(excel_bytes)

    print(f"Done! 3-Sheet Client-Ready Excel ban gaya hai: {out_path}")