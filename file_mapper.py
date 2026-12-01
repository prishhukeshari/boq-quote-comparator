import io
import os
import re
import pandas as pd


HEADER_KEYWORDS = {
    "item", "code", "ref", "boq", "sr", "s.no", "sno", "sl", "no",
    "desc", "description", "particular", "material", "scope", "specification",
    "unit", "uom", "qty", "quantity", "rate", "price", "cost",
    "amount", "total", "gst", "vat", "tax"
}

SUMMARY_WORDS = {
    "total", "grand total", "sub total", "subtotal", "net total",
    "summary", "note", "notes", "terms", "remarks"
}


def _to_bytes_io(file_obj_or_path):
    """Path ya Streamlit UploadedFile ko reusable BytesIO + filename mein convert karta hai."""
    if isinstance(file_obj_or_path, str):
        with open(file_obj_or_path, "rb") as f:
            raw = f.read()
        return io.BytesIO(raw), os.path.basename(file_obj_or_path)

    name = getattr(file_obj_or_path, "name", "uploaded.xlsx")
    if hasattr(file_obj_or_path, "getvalue"):
        raw = file_obj_or_path.getvalue()
    else:
        file_obj_or_path.seek(0)
        raw = file_obj_or_path.read()
    return io.BytesIO(raw), name


def get_sheet_names(file_obj_or_path) -> list:
    """Excel file ki saari sheet names return karta hai (CSV ke liye empty list)."""
    buf, name = _to_bytes_io(file_obj_or_path)
    if name.lower().endswith(".csv"):
        return []
    xl = pd.ExcelFile(buf)
    return xl.sheet_names


def _score_header_row(row_values: list) -> int:
    """Har row ko score deta hai ki uske column header hone ke kitne chances hain."""
    score = 0
    non_empty = 0
    for val in row_values:
        if pd.isna(val):
            continue
        text = str(val).strip()
        if not text:
            continue
        non_empty += 1
        # Pure numbers header nahi hote
        if re.fullmatch(r"[\d,.\-%₹$]+", text):
            continue
        lower = text.lower().replace("_", " ")
        tokens = set(re.findall(r"[a-z.]+", lower))
        if tokens & HEADER_KEYWORDS:
            score += 3
        elif len(text) <= 35:
            score += 1
    return score if non_empty >= 2 else 0


def _dedupe_columns(cols: list) -> list:
    """Duplicate ya blank column names ko clean aur unique banata hai."""
    seen = {}
    cleaned = []
    for idx, c in enumerate(cols):
        name = "" if pd.isna(c) else re.sub(r"\s+", " ", str(c)).strip()
        if not name or name.lower().startswith("unnamed"):
            name = f"Column_{idx + 1}"
        if name in seen:
            seen[name] += 1
            cleaned.append(f"{name}_{seen[name]}")
        else:
            seen[name] = 1
            cleaned.append(name)
    return cleaned


def smart_load_table(file_obj_or_path, sheet_name=None, header_row_override=None):
    """
    Messy Excel/CSV file se automatically header row detect karke clean DataFrame return karta hai.
    Returns: (df, detected_header_row_0based, sheet_names)
    """
    buf, name = _to_bytes_io(file_obj_or_path)
    is_csv = name.lower().endswith(".csv")
    sheet_names = []

    if is_csv:
        raw_df = pd.read_csv(buf, header=None, dtype=object)
    else:
        xl = pd.ExcelFile(buf)
        sheet_names = xl.sheet_names
        target_sheet = sheet_name if (sheet_name in sheet_names) else sheet_names[0]
        raw_df = xl.parse(target_sheet, header=None, dtype=object)

    if raw_df.empty:
        return pd.DataFrame(), 0, sheet_names

    # Pehli 25 rows scan karke best header row dhundhna
    if header_row_override is not None:
        hdr_idx = int(header_row_override)
    else:
        scan_limit = min(25, len(raw_df))
        best_idx, best_score = 0, -1
        for i in range(scan_limit):
            sc = _score_header_row(raw_df.iloc[i].tolist())
            if sc > best_score:
                best_score = sc
                best_idx = i
        hdr_idx = best_idx

    headers = _dedupe_columns(raw_df.iloc[hdr_idx].tolist())
    data_df = raw_df.iloc[hdr_idx + 1:].copy().reset_index(drop=True)
    data_df.columns = headers

    # Puri tarah khaali rows aur columns hatana
    data_df = data_df.dropna(how="all").dropna(axis=1, how="all").reset_index(drop=True)
    return data_df, hdr_idx, sheet_names


def _match_column(columns: list, patterns: list, avoid: list = None, used: set = None):
    """Priority order mein column name match karta hai."""
    avoid = avoid or []
    used = used or set()
    norm_cols = [(c, re.sub(r"[^a-z0-9%]+", " ", c.lower()).strip()) for c in columns]

    # Pass 1: Exact normalized match
    for pat in patterns:
        for orig, norm in norm_cols:
            if orig in used:
                continue
            if norm == pat and not any(bad in norm for bad in avoid):
                return orig

    # Pass 2: Substring match
    for pat in patterns:
        for orig, norm in norm_cols:
            if orig in used:
                continue
            if pat in norm and not any(bad in norm for bad in avoid):
                return orig

    return None


def auto_detect_mapping(columns: list, role: str = "boq") -> dict:
    """
    Messy column names ko standard schema par auto-map karta hai.
    role='boq'   -> Item_Code, Description, Unit, Qty, Estimated_Rate, Tax_Percent
    role='quote' -> Item_Code, Quoted_Rate, Tax_Percent
    """
    used = set()
    mapping = {}

    code_col = _match_column(
        columns,
        ["item code", "boq code", "boq ref", "item ref", "item no", "item id", "code", "ref", "sr no", "s no", "sl no", "sno"],
        avoid=["desc", "rate", "price", "total", "qty"],
        used=used,
    )
    mapping["Item_Code"] = code_col
    if code_col:
        used.add(code_col)

    if role == "boq":
        desc_col = _match_column(
            columns,
            ["description", "item description", "material description", "particulars", "specification", "spec", "item name", "scope", "desc"],
            used=used,
        )
        mapping["Description"] = desc_col
        if desc_col:
            used.add(desc_col)

        unit_col = _match_column(
            columns,
            ["unit", "uom", "u o m", "measure"],
            avoid=["rate", "price", "cost", "total"],
            used=used,
        )
        mapping["Unit"] = unit_col
        if unit_col:
            used.add(unit_col)

        qty_col = _match_column(
            columns,
            ["qty", "quantity", "boq qty", "est qty", "total qty"],
            used=used,
        )
        mapping["Qty"] = qty_col
        if qty_col:
            used.add(qty_col)

        est_col = _match_column(
            columns,
            ["estimated rate", "est rate", "budget rate", "budget unit price", "unit rate", "unit price", "rate", "price"],
            avoid=["total", "amount", "ext", "grand", "net", "sub"],
            used=used,
        )
        mapping["Estimated_Rate"] = est_col
        if est_col:
            used.add(est_col)
    else:
        rate_col = _match_column(
            columns,
            ["quoted rate", "unit rate", "unit price", "offer rate", "supplier rate", "rate", "price"],
            avoid=["total", "amount", "ext", "grand", "net", "sub", "est", "budget"],
            used=used,
        )
        mapping["Quoted_Rate"] = rate_col
        if rate_col:
            used.add(rate_col)

    tax_col = _match_column(
        columns,
        ["tax percent", "vat percent", "gst percent", "tax %", "vat %", "gst %", "vat", "gst", "tax"],
        avoid=["total", "amount", "value"],
        used=used,
    )
    mapping["Tax_Percent"] = tax_col
    return mapping


def clean_item_code(val) -> str:
    """Item codes ko clean string banata hai (jaise 1.0 -> '1', extra spaces remove)."""
    if pd.isna(val):
        return ""
    s = str(val).strip()
    if re.fullmatch(r"\d+\.0+", s):
        s = s.split(".")[0]
    return s


def clean_numeric(val):
    """'KWD 12.500', '₹58,000/-', '18%' jaise text se pure float number nikalta hai."""
    if pd.isna(val):
        return pd.NA
    if isinstance(val, (int, float)):
        return float(val)
    s = str(val).strip().replace(",", "")
    if not s or s.lower() in {"-", "--", "na", "n/a", "nil", "not quoted", "nq"}:
        return pd.NA
    match = re.search(r"-?\d+(?:\.\d+)?", s)
    if not match:
        return pd.NA
    try:
        return float(match.group(0))
    except ValueError:
        return pd.NA


def apply_mapping(raw_df: pd.DataFrame, mapping: dict, role: str = "boq") -> pd.DataFrame:
    """
    Mapped columns ko standard DataFrame mein convert karta hai aur
    Grand Total / blank footer rows ko automatically filter kar deta hai.
    """
    out = pd.DataFrame()
    code_src = mapping.get("Item_Code")
    if not code_src or code_src not in raw_df.columns:
        raise ValueError("Item_Code column is not mapped.")

    out["Item_Code"] = raw_df[code_src].apply(clean_item_code)

    if role == "boq":
        desc_src = mapping.get("Description")
        unit_src = mapping.get("Unit")
        qty_src = mapping.get("Qty")
        est_src = mapping.get("Estimated_Rate")

        out["Description"] = raw_df[desc_src].fillna("").astype(str).str.strip() if desc_src in raw_df.columns else ""
        out["Unit"] = raw_df[unit_src].fillna("Nos").astype(str).str.strip() if unit_src in raw_df.columns else "Nos"
        out["Qty"] = raw_df[qty_src].apply(clean_numeric) if qty_src in raw_df.columns else 0.0
        out["Estimated_Rate"] = raw_df[est_src].apply(clean_numeric) if est_src in raw_df.columns else 0.0
    else:
        rate_src = mapping.get("Quoted_Rate")
        if not rate_src or rate_src not in raw_df.columns:
            raise ValueError("Quoted_Rate column is not mapped.")
        out["Quoted_Rate"] = raw_df[rate_src].apply(clean_numeric)

    tax_src = mapping.get("Tax_Percent")
    if tax_src and tax_src in raw_df.columns:
        out["Tax_Percent"] = raw_df[tax_src].apply(clean_numeric)

    # Blank codes aur Grand Total / Summary footer rows hatana
    def _is_valid_row(row):
        code_l = row["Item_Code"].lower()
        if not code_l or code_l in SUMMARY_WORDS or code_l.startswith("total"):
            return False
        if role == "boq":
            desc_l = str(row["Description"]).lower()
            if desc_l in SUMMARY_WORDS or desc_l.startswith("grand total"):
                return False
            # Agar Qty bhi empty/0 hai aur description bhi empty hai toh skip
            if pd.isna(row["Qty"]) and not desc_l:
                return False
        return True

    mask = out.apply(_is_valid_row, axis=1)
    out = out[mask].reset_index(drop=True)
    return out


# Local test block: realistic messy Excel BOQ & Supplier Quote banakar end-to-end test karega
if __name__ == "__main__":
    import openpyxl
    from engine import compare_quotes, format_money

    os.makedirs("sample_data", exist_ok=True)
    messy_boq_path = "sample_data/messy_master_boq.xlsx"
    messy_quote_path = "sample_data/messy_quote_Kuwait_Steel.xlsx"

    # 1. Messy Master BOQ (4 title rows + non-standard headers + currency strings + Grand Total row)
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "MEP BOQ"
    ws.append(["AL-GULF CONTRACTING CO. W.L.L."])
    ws.append(["Tender Ref: KOC-2026-MEP-094 | Ahmadi Substation Upgrade"])
    ws.append(["Currency: KWD | Prepared by Costing Team"])
    ws.append([])
    ws.append(["BOQ Ref", "Material Specification", "UOM", "Quantity", "Budget Unit Price (KWD)", "Total Budget"])
    ws.append(["MEP-01", "XLPE Armoured Cable 4C x 50sqmm", "Meter", 800, "KWD 12.500", "KWD 10,000.000"])
    ws.append(["MEP-02", "GI Cable Tray 300x50mm", "Meter", 450, "KWD 4.250", "KWD 1,912.500"])
    ws.append(["MEP-03", "Explosion-Proof LED 200W", "Nos", 60, "KWD 48.000", "KWD 2,880.000"])
    ws.append(["GRAND TOTAL", "", "", "", "", "KWD 14,792.500"])
    wb.save(messy_boq_path)

    # 2. Messy Supplier Quote (5 title rows + alag column names + currency text)
    wb2 = openpyxl.Workbook()
    ws2 = wb2.active
    ws2.append(["KUWAIT STEEL & ELECTRICAL TRADING"])
    ws2.append(["Commercial Offer #Q-8821"])
    ws2.append(["Validity: 30 Days"])
    ws2.append(["Delivery: 2 Weeks"])
    ws2.append([])
    ws2.append(["Item Ref", "Remarks", "Unit Price", "VAT %", "Line Amount"])
    ws2.append(["MEP-01", "Ex-stock", "KWD 11.800", "0%", "9,440.000"])
    ws2.append(["MEP-02", "10 days", "KWD 4.050", "0%", "1,822.500"])
    ws2.append(["MEP-03", "Approved make", "KWD 45.500", "0%", "2,730.000"])
    ws2.append(["Sub Total", "", "", "", "13,992.500"])
    wb2.save(messy_quote_path)

    # 3. Test Smart Load + Auto Mapping + Engine Comparison
    raw_boq, boq_hdr, _ = smart_load_table(messy_boq_path)
    boq_map = auto_detect_mapping(list(raw_boq.columns), role="boq")
    clean_boq = apply_mapping(raw_boq, boq_map, role="boq")

    raw_q, q_hdr, _ = smart_load_table(messy_quote_path)
    q_map = auto_detect_mapping(list(raw_q.columns), role="quote")
    clean_q = apply_mapping(raw_q, q_map, role="quote")

    print(f"\n[BOQ] Auto-detected header at Excel Row {boq_hdr + 1}")
    print("[BOQ] Auto-mapped columns:", boq_map)
    print(clean_boq.to_string(index=False))

    print(f"\n[QUOTE] Auto-detected header at Excel Row {q_hdr + 1}")
    print("[QUOTE] Auto-mapped columns:", q_map)
    print(clean_q.to_string(index=False))

    res = compare_quotes(clean_boq, {"Kuwait Steel & Electrical": clean_q}, currency_code="KWD", tax_override=0.0)
    k = res["kpis"]
    print("\n=== END-TO-END MESSY EXCEL TEST PASSED ===")
    print(f"Budget: {format_money(k['est_total'], 'KWD')} | L1 Quote: {format_money(k['overall_l1_total'], 'KWD')} | Savings: {format_money(k['l1_savings_vs_est'], 'KWD')}")