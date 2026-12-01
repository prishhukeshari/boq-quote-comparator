import pandas as pd


# Single source of truth for currencies (engine, exporter aur app teeno yahi use karenge)
CURRENCIES = {
    "KWD": {"name": "Kuwaiti Dinar (KWD)", "symbol": "KWD ", "decimals": 3, "excel_fmt": '"KWD "#,##0.000', "default_tax": 0.0, "tax_label": "VAT"},
    "INR": {"name": "Indian Rupee (INR)", "symbol": "₹", "decimals": 2, "excel_fmt": "₹#,##0.00", "default_tax": 18.0, "tax_label": "GST"},
    "USD": {"name": "US Dollar (USD)", "symbol": "$", "decimals": 2, "excel_fmt": "$#,##0.00", "default_tax": 0.0, "tax_label": "Tax"},
    "GBP": {"name": "British Pound (GBP)", "symbol": "£", "decimals": 2, "excel_fmt": "£#,##0.00", "default_tax": 20.0, "tax_label": "VAT"},
    "AED": {"name": "UAE Dirham (AED)", "symbol": "AED ", "decimals": 2, "excel_fmt": '"AED "#,##0.00', "default_tax": 5.0, "tax_label": "VAT"},
    "BHD": {"name": "Bahraini Dinar (BHD)", "symbol": "BHD ", "decimals": 3, "excel_fmt": '"BHD "#,##0.000', "default_tax": 10.0, "tax_label": "VAT"},
    "OMR": {"name": "Omani Rial (OMR)", "symbol": "OMR ", "decimals": 3, "excel_fmt": '"OMR "#,##0.000', "default_tax": 5.0, "tax_label": "VAT"},
}


def format_money(val, currency_code: str = "KWD") -> str:
    """Currency ke hisaab se sahi decimals (2 ya 3) ke saath amount format karta hai."""
    if pd.isna(val):
        return "-"
    cfg = CURRENCIES.get(currency_code, CURRENCIES["USD"])
    dec = cfg["decimals"]
    return f"{cfg['symbol']}{float(val):,.{dec}f}"


def load_file(file_obj_or_path) -> pd.DataFrame:
    """Excel ya CSV file read karne ka helper function."""
    name = file_obj_or_path if isinstance(file_obj_or_path, str) else file_obj_or_path.name
    if name.lower().endswith(".csv"):
        df = pd.read_csv(file_obj_or_path)
    else:
        df = pd.read_excel(file_obj_or_path)
    df.columns = [str(c).strip() for c in df.columns]
    return df


def _find_tax_column(df: pd.DataFrame):
    """File mein Tax_Percent, VAT_Percent ya GST_Percent column auto-detect karta hai."""
    candidates = {"tax_percent", "vat_percent", "gst_percent", "tax_%", "vat_%", "gst_%"}
    for col in df.columns:
        if col.lower().replace(" ", "_") in candidates:
            return col
    return None


def detect_anomalies(
    comp_df: pd.DataFrame,
    supplier_names: list,
    low_flag_pct: float = -25.0,
    high_flag_pct: float = 20.0,
) -> pd.DataFrame:
    cols = [
        "Severity", "Flag_Type", "Item_Code", "Description", "Supplier",
        "Est_Rate", "Quoted_Rate", "Deviation_Pct", "Recommended_Action"
    ]
    flags = []

    for _, row in comp_df.iterrows():
        code = row["Item_Code"]
        desc = row["Description"]
        est_rate = float(row["Estimated_Rate"]) if pd.notna(row["Estimated_Rate"]) else 0.0

        for sup in supplier_names:
            q_rate = row.get(f"{sup}__Rate")

            if pd.isna(q_rate):
                flags.append({
                    "Severity": "High",
                    "Flag_Type": "Not Quoted",
                    "Item_Code": code,
                    "Description": desc,
                    "Supplier": sup,
                    "Est_Rate": est_rate,
                    "Quoted_Rate": pd.NA,
                    "Deviation_Pct": pd.NA,
                    "Recommended_Action": "Request missing quote or exclude vendor from full-package award.",
                })
                continue

            q_rate_f = float(q_rate)
            if est_rate > 0:
                dev_pct = round(((q_rate_f - est_rate) / est_rate) * 100.0, 2)
                if dev_pct <= low_flag_pct:
                    flags.append({
                        "Severity": "High",
                        "Flag_Type": "Abnormally Low",
                        "Item_Code": code,
                        "Description": desc,
                        "Supplier": sup,
                        "Est_Rate": est_rate,
                        "Quoted_Rate": q_rate_f,
                        "Deviation_Pct": dev_pct,
                        "Recommended_Action": "Verify technical spec, UOM, or pricing typo before awarding L1.",
                    })
                elif dev_pct >= high_flag_pct:
                    flags.append({
                        "Severity": "Medium",
                        "Flag_Type": "Over-Budget",
                        "Item_Code": code,
                        "Description": desc,
                        "Supplier": sup,
                        "Est_Rate": est_rate,
                        "Quoted_Rate": q_rate_f,
                        "Deviation_Pct": dev_pct,
                        "Recommended_Action": "Negotiate rate down or confirm if premium brand/spec is quoted.",
                    })

    if not flags:
        return pd.DataFrame(columns=cols)

    anomalies_df = pd.DataFrame(flags)
    sev_order = {"High": 0, "Medium": 1, "Low": 2}
    anomalies_df["_sev_rank"] = anomalies_df["Severity"].map(sev_order).fillna(9)
    anomalies_df = (
        anomalies_df.sort_values(by=["_sev_rank", "Item_Code", "Supplier"])
        .drop(columns=["_sev_rank"])
        .reset_index(drop=True)
    )
    return anomalies_df


def compare_quotes(
    master_df: pd.DataFrame,
    supplier_dfs: dict,
    currency_code: str = "KWD",
    tax_override=None,
    tax_label: str = None,
    low_flag_pct: float = -25.0,
    high_flag_pct: float = 20.0,
    commercial_terms: dict = None,
):
    cfg = CURRENCIES.get(currency_code, CURRENCIES["USD"])
    dec = cfg["decimals"]
    active_tax_label = tax_label or cfg["tax_label"]
    commercial_terms = commercial_terms or {}

    boq = master_df.copy()
    boq["Item_Code"] = boq["Item_Code"].astype(str).str.strip()
    boq = boq.drop_duplicates(subset=["Item_Code"], keep="first").reset_index(drop=True)
    boq["Qty"] = pd.to_numeric(boq["Qty"], errors="coerce").fillna(0.0)
    boq["Estimated_Rate"] = pd.to_numeric(boq["Estimated_Rate"], errors="coerce").fillna(0.0)

    if tax_override is not None:
        boq["Tax_Percent"] = float(tax_override)
    else:
        tax_col = _find_tax_column(boq)
        if tax_col:
            boq["Tax_Percent"] = pd.to_numeric(boq[tax_col], errors="coerce").fillna(cfg["default_tax"])
        else:
            boq["Tax_Percent"] = cfg["default_tax"]

    boq["Est_Basic"] = (boq["Qty"] * boq["Estimated_Rate"]).round(dec)
    boq["Est_Tax"] = (boq["Est_Basic"] * (boq["Tax_Percent"] / 100.0)).round(dec)
    boq["Est_Total"] = (boq["Est_Basic"] + boq["Est_Tax"]).round(dec)

    comp = boq[
        ["Item_Code", "Description", "Unit", "Qty", "Estimated_Rate", "Tax_Percent", "Est_Basic", "Est_Total"]
    ].copy()

    supplier_names = list(supplier_dfs.keys())
    vendor_summary_rows = []
    total_items = len(comp)

    for sup in supplier_names:
        sdf = supplier_dfs[sup].copy()
        sdf["Item_Code"] = sdf["Item_Code"].astype(str).str.strip()
        sdf = sdf.drop_duplicates(subset=["Item_Code"], keep="last")
        sdf["Quoted_Rate"] = pd.to_numeric(sdf["Quoted_Rate"], errors="coerce")
        sdf.loc[sdf["Quoted_Rate"] <= 0, "Quoted_Rate"] = pd.NA

        if tax_override is not None:
            sdf["Sup_Tax_Pct"] = float(tax_override)
        else:
            sup_tax_col = _find_tax_column(sdf)
            if sup_tax_col:
                sdf["Sup_Tax_Pct"] = pd.to_numeric(sdf[sup_tax_col], errors="coerce")
            else:
                sdf["Sup_Tax_Pct"] = pd.NA

        merged = comp[["Item_Code", "Qty", "Tax_Percent"]].merge(
            sdf[["Item_Code", "Quoted_Rate", "Sup_Tax_Pct"]],
            on="Item_Code",
            how="left",
        )

        effective_tax = merged["Sup_Tax_Pct"].fillna(merged["Tax_Percent"])

        rate_col = f"{sup}__Rate"
        basic_col = f"{sup}__Basic"
        tax_col_name = f"{sup}__Tax"
        total_col = f"{sup}__Total"

        comp[rate_col] = merged["Quoted_Rate"].values
        comp[basic_col] = (comp["Qty"] * comp[rate_col]).round(dec)
        comp[tax_col_name] = (comp[basic_col] * (effective_tax.values / 100.0)).round(dec)
        comp[total_col] = (comp[basic_col] + comp[tax_col_name]).round(dec)

        quoted_count = int(comp[rate_col].notna().sum())
        sup_basic_sum = round(float(comp[basic_col].sum(skipna=True)), dec)
        sup_tax_sum = round(float(comp[tax_col_name].sum(skipna=True)), dec)
        sup_grand_total = round(float(comp[total_col].sum(skipna=True)), dec)

        est_grand_total = round(float(comp["Est_Total"].sum()), dec)
        variance_amt = round(sup_grand_total - est_grand_total, dec)
        variance_pct = round((variance_amt / est_grand_total * 100.0), 2) if est_grand_total > 0 else 0.0

        terms = commercial_terms.get(sup, {})
        vendor_summary_rows.append({
            "Supplier": sup,
            "Quoted_Count": quoted_count,
            "Items_Quoted": f"{quoted_count}/{total_items}",
            "Is_Complete": quoted_count == total_items,
            "Basic_Total": sup_basic_sum,
            "Tax_Total": sup_tax_sum,
            "Grand_Total": sup_grand_total,
            "Variance_vs_Est": variance_amt,
            "Variance_Pct": variance_pct,
            "Delivery": str(terms.get("Delivery", "") or "-").strip(),
            "Payment_Terms": str(terms.get("Payment_Terms", "") or "-").strip(),
            "Validity": str(terms.get("Validity", "") or "-").strip(),
            "Remarks": str(terms.get("Remarks", "") or "-").strip(),
        })

    l1_suppliers, l1_rates, l1_totals = [], [], []
    for _, row in comp.iterrows():
        valid_totals = {
            sup: row[f"{sup}__Total"]
            for sup in supplier_names
            if pd.notna(row[f"{sup}__Total"]) and row[f"{sup}__Total"] > 0
        }
        if valid_totals:
            best_sup = min(valid_totals, key=valid_totals.get)
            l1_suppliers.append(best_sup)
            l1_rates.append(row[f"{best_sup}__Rate"])
            l1_totals.append(round(float(valid_totals[best_sup]), dec))
        else:
            l1_suppliers.append("Not Quoted")
            l1_rates.append(pd.NA)
            l1_totals.append(0.0)

    comp["L1_Supplier"] = l1_suppliers
    comp["L1_Rate"] = l1_rates
    comp["L1_Total"] = l1_totals
    comp["Savings_vs_Est"] = (comp["Est_Total"] - comp["L1_Total"]).round(dec)

    anomalies_df = detect_anomalies(
        comp,
        supplier_names,
        low_flag_pct=low_flag_pct,
        high_flag_pct=high_flag_pct,
    )
    flag_counts = anomalies_df["Supplier"].value_counts().to_dict() if not anomalies_df.empty else {}

    vendor_summary_df = pd.DataFrame(vendor_summary_rows)
    vendor_summary_df["Red_Flags"] = vendor_summary_df["Supplier"].map(flag_counts).fillna(0).astype(int)
    vendor_summary_df = vendor_summary_df.sort_values(
        by=["Is_Complete", "Quoted_Count", "Grand_Total"],
        ascending=[False, False, True],
    ).reset_index(drop=True)

    vendor_summary_df["Rank"] = [f"L{i+1}" for i in range(len(vendor_summary_df))]
    cols_order = [
        "Rank", "Supplier", "Items_Quoted", "Red_Flags", "Basic_Total",
        "Tax_Total", "Grand_Total", "Variance_vs_Est", "Variance_Pct",
        "Delivery", "Payment_Terms", "Validity", "Remarks", "Is_Complete"
    ]
    vendor_summary_df = vendor_summary_df[cols_order]

    est_total = round(float(comp["Est_Total"].sum()), dec)
    overall_l1_row = vendor_summary_df.iloc[0]
    overall_l1_vendor = overall_l1_row["Supplier"]
    overall_l1_total = round(float(overall_l1_row["Grand_Total"]), dec)
    split_order_total = round(float(comp["L1_Total"].sum()), dec)
    total_flags = int(len(anomalies_df))
    high_flags = int((anomalies_df["Severity"] == "High").sum()) if not anomalies_df.empty else 0

    kpis = {
        "total_items": total_items,
        "total_suppliers": len(supplier_names),
        "est_total": est_total,
        "overall_l1_vendor": overall_l1_vendor,
        "overall_l1_total": overall_l1_total,
        "l1_savings_vs_est": round(est_total - overall_l1_total, dec),
        "split_order_total": split_order_total,
        "split_savings_vs_est": round(est_total - split_order_total, dec),
        "extra_split_savings": round(overall_l1_total - split_order_total, dec),
        "total_flags": total_flags,
        "high_severity_flags": high_flags,
    }

    meta = {
        "currency_code": currency_code,
        "currency_symbol": cfg["symbol"],
        "decimals": dec,
        "excel_fmt": cfg["excel_fmt"],
        "tax_label": active_tax_label,
        "tax_override": tax_override,
        "low_flag_pct": low_flag_pct,
        "high_flag_pct": high_flag_pct,
    }

    return {
        "comparison_df": comp,
        "vendor_summary_df": vendor_summary_df,
        "anomalies_df": anomalies_df,
        "kpis": kpis,
        "supplier_names": supplier_names,
        "meta": meta,
    }
