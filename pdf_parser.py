import io
import os
import re
import pandas as pd
import pdfplumber


def _clean_cell(cell) -> str:
    if cell is None:
        return ""
    return re.sub(r"\s+", " ", str(cell)).strip()


def _parse_number(val):
    """Currency symbols (KWD, ₹, $, AED) aur commas hata kar numeric float nikalta hai."""
    if val is None:
        return None
    s = _clean_cell(val).replace(",", "")
    if not s or s in {"-", "--", "N/A", "NA", "Not Quoted"}:
        return None
    match = re.search(r"\d+(?:\.\d+)?", s)
    if not match:
        return None
    try:
        return float(match.group(0))
    except ValueError:
        return None


def _detect_columns(header_row: list):
    """PDF table header se Item_Code, Quoted_Rate aur Tax_Percent column index dhundhta hai."""
    norm = [c.lower().replace("_", " ").strip() for c in header_row]
    code_idx = None
    rate_idx = None
    tax_idx = None

    # 1. Item Code column
    code_keys = ["item code", "boq code", "boq ref", "item no", "item #", "code", "sr no", "s.no", "ref"]
    for key in code_keys:
        for i, h in enumerate(norm):
            if key in h:
                code_idx = i
                break
        if code_idx is not None:
            break

    # 2. Unit Rate column (Total / Amount columns ko avoid karte hue)
    rate_keys = ["quoted rate", "unit rate", "unit price", "rate", "price"]
    avoid_keys = ["total", "amount", "ext", "net", "sub", "grand"]
    for key in rate_keys:
        for i, h in enumerate(norm):
            if key in h and not any(bad in h for bad in avoid_keys):
                rate_idx = i
                break
        if rate_idx is not None:
            break

    # 3. Optional Tax / VAT / GST column
    tax_keys = ["tax %", "vat %", "gst %", "tax percent", "vat percent", "gst percent", "vat", "gst", "tax"]
    for key in tax_keys:
        for i, h in enumerate(norm):
            if key in h and "total" not in h and "amount" not in h:
                tax_idx = i
                break
        if tax_idx is not None:
            break

    return code_idx, rate_idx, tax_idx


def extract_quote_from_pdf(pdf_file, master_df: pd.DataFrame = None):
    """
    Supplier PDF quotation se Item_Code, Quoted_Rate (aur optional Tax_Percent) extract karta hai.
    Returns: (df, method_used, warnings_list)
    """
    if isinstance(pdf_file, str):
        source = pdf_file
    elif hasattr(pdf_file, "getvalue"):
        source = io.BytesIO(pdf_file.getvalue())
    else:
        pdf_file.seek(0)
        source = io.BytesIO(pdf_file.read())

    known_codes = {}
    qty_lookup = {}
    if master_df is not None and "Item_Code" in master_df.columns:
        for _, r in master_df.iterrows():
            raw_code = str(r["Item_Code"]).strip()
            known_codes[raw_code.upper()] = raw_code
            if "Qty" in master_df.columns:
                try:
                    qty_lookup[raw_code.upper()] = float(r["Qty"])
                except (TypeError, ValueError):
                    pass

    extracted_rows = []
    warnings = []
    method_used = "table"

    with pdfplumber.open(source) as pdf:
        # --- Method 1: Structured Table Extraction ---
        last_col_map = None
        for page in pdf.pages:
            tables = page.extract_tables() or []
            for table in tables:
                cleaned = [[_clean_cell(c) for c in row] for row in table if row and any(_clean_cell(c) for c in row)]
                if not cleaned:
                    continue

                header_idx = None
                col_map = None
                for r_i, row in enumerate(cleaned[:5]):
                    c_idx, rt_idx, tx_idx = _detect_columns(row)
                    if c_idx is not None and rt_idx is not None:
                        header_idx = r_i
                        col_map = (c_idx, rt_idx, tx_idx)
                        last_col_map = col_map
                        break

                if col_map is None and last_col_map is not None:
                    # Multi-page continuation table bina repeat header ke
                    col_map = last_col_map
                    data_rows = cleaned
                elif col_map is not None:
                    data_rows = cleaned[header_idx + 1:]
                else:
                    continue

                c_idx, rt_idx, tx_idx = col_map
                for row in data_rows:
                    if max(c_idx, rt_idx) >= len(row):
                        continue
                    raw_code = row[c_idx].strip()
                    if not raw_code or raw_code.lower() in {"total", "grand total", "subtotal", "sub total"}:
                        continue

                    rate_val = _parse_number(row[rt_idx])
                    if rate_val is None or rate_val <= 0:
                        continue

                    tax_val = None
                    if tx_idx is not None and tx_idx < len(row):
                        tax_val = _parse_number(row[tx_idx])

                    # Agar master BOQ diya gaya hai toh canonical casing match karein
                    matched_code = known_codes.get(raw_code.upper(), raw_code)
                    if known_codes and raw_code.upper() not in known_codes:
                        continue

                    row_dict = {"Item_Code": matched_code, "Quoted_Rate": rate_val}
                    if tax_val is not None:
                        row_dict["Tax_Percent"] = tax_val
                    extracted_rows.append(row_dict)

        # --- Method 2: Smart Text Fallback (agar PDF mein table borders na hon) ---
        if not extracted_rows and known_codes:
            method_used = "text_fallback"
            full_text = "\n".join((page.extract_text() or "") for page in pdf.pages)
            for line in full_text.splitlines():
                line_clean = line.strip()
                if not line_clean:
                    continue
                for code_upper, canonical_code in known_codes.items():
                    if re.search(rf"\b{re.escape(code_upper)}\b", line_clean, flags=re.IGNORECASE):
                        # Code ke baad ke numbers nikalna
                        after_code = re.split(re.escape(code_upper), line_clean, maxsplit=1, flags=re.IGNORECASE)[-1]
                        nums = [float(n.replace(",", "")) for n in re.findall(r"\d[\d,]*(?:\.\d+)?", after_code)]
                        if not nums:
                            continue

                        chosen_rate = None
                        expected_qty = qty_lookup.get(code_upper)

                        # Math cross-check: Qty * Rate == Line Total
                        if expected_qty and expected_qty > 0 and len(nums) >= 2:
                            for i_n, cand in enumerate(nums):
                                for j_n, tot in enumerate(nums):
                                    if i_n != j_n and tot > 0 and abs((expected_qty * cand) - tot) / tot <= 0.02:
                                        chosen_rate = cand
                                        break
                                if chosen_rate is not None:
                                    break

                        if chosen_rate is None:
                            chosen_rate = nums[-2] if len(nums) >= 2 else nums[-1]

                        if chosen_rate and chosen_rate > 0:
                            extracted_rows.append({"Item_Code": canonical_code, "Quoted_Rate": chosen_rate})

    if not extracted_rows:
        warnings.append("No item rates could be auto-extracted from this PDF. Check if the PDF is a scanned image or uses different item codes.")
        return pd.DataFrame(columns=["Item_Code", "Quoted_Rate"]), method_used, warnings

    df = pd.DataFrame(extracted_rows).drop_duplicates(subset=["Item_Code"], keep="last").reset_index(drop=True)
    return df, method_used, warnings


# Local test block: sample PDF quote banakar parser test karega
if __name__ == "__main__":
    from fpdf import FPDF

    os.makedirs("sample_data", exist_ok=True)
    sample_pdf_path = "sample_data/quote_Al_Noor_MEP_PDF.pdf"

    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Helvetica", "B", 14)
    pdf.cell(0, 10, "AL-NOOR MEP SUPPLIES W.L.L. - COMMERCIAL QUOTATION", align="C")
    pdf.ln(12)

    pdf.set_font("Helvetica", "", 10)
    pdf.cell(0, 6, "Currency: KWD  |  Validity: 30 Days  |  Delivery: Ex-Stock Kuwait")
    pdf.ln(10)

    # Table Header
    col_widths = [24, 72, 18, 18, 28, 30]
    headers = ["Item Code", "Description", "Unit", "Qty", "Unit Rate", "Total (KWD)"]
    pdf.set_font("Helvetica", "B", 9)
    for w, h in zip(col_widths, headers):
        pdf.cell(w, 8, h, border=1, align="C")
    pdf.ln(8)

    # Table Rows (Kuwait Demo BOQ ke matching item codes)
    rows = [
        ("MEP-01", "XLPE Armoured Power Cable 4C x 50sqmm", "Meter", "800", "KWD 11.750", "9,400.000"),
        ("MEP-02", "Galvanized Steel Cable Tray 300x50mm", "Meter", "450", "KWD 4.100", "1,845.000"),
        ("MEP-03", "Industrial Explosion-Proof LED 200W", "Nos", "60", "KWD 44.800", "2,688.000"),
        ("MEP-04", "Seamless Carbon Steel Pipe Sch40 (4in)", "Meter", "300", "KWD 18.200", "5,460.000"),
        ("MEP-05", "Main Distribution Board 400A IP65", "Set", "6", "KWD 398.000", "2,388.000"),
    ]
    pdf.set_font("Helvetica", "", 8)
    for row in rows:
        for w, val in zip(col_widths, row):
            pdf.cell(w, 8, val, border=1)
        pdf.ln(8)

    pdf.output(sample_pdf_path)
    print(f"Sample PDF created: {sample_pdf_path}")

    # Test Extraction
    df_out, method, warns = extract_quote_from_pdf(sample_pdf_path)
    print(f"\n=== PDF EXTRACTION TEST (Method: {method}) ===")
    print(df_out.to_string(index=False))
    if warns:
        print("Warnings:", warns)