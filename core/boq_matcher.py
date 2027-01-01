import re
import pandas as pd
from rapidfuzz import fuzz, process
UNIT_FACTORS = {("KG","MT"):0.001,("MT","KG"):1000.0,("G","KG"):0.001,("KG","G"):1000.0,("CM","M"):0.01,("M","CM"):100.0,("MM","M"):0.001,("M","MM"):1000.0}
SPEC_KEYWORDS = {"ASTM","BS","IEC","ISO","PN16","PN25","SCH40","SCH80","GRADE","IP65","IP67"}
def normalize_unit(unit: str) -> str:
    u = re.sub(r"[^A-Z0-9??]", "", str(unit or "").upper())
    return {"M2":"M?","SQM":"M?","M3":"M?","CUM":"M?","NOS":"PCS","NO":"PCS","EA":"PCS"}.get(u, u)
def extract_specs(text: str) -> set[str]:
    upper = str(text or "").upper()
    return {k for k in SPEC_KEYWORDS if k in upper}
def convert_qty(qty: float, from_unit: str, to_unit: str) -> tuple[float, bool]:
    u1, u2 = normalize_unit(from_unit), normalize_unit(to_unit)
    if u1 == u2: return float(qty), True
    f = UNIT_FACTORS.get((u1, u2))
    return (float(qty), False) if f is None else (round(float(qty)*f, 4), True)
def match_quotes_to_boq(boq_df: pd.DataFrame, quotes_df: pd.DataFrame, threshold: int = 72) -> pd.DataFrame:
    boq_items = boq_df["description"].astype(str).tolist(); out = []
    for idx, q in quotes_df.iterrows():
        q_desc = str(q.get("description","")); best = process.extractOne(q_desc, boq_items, scorer=fuzz.token_set_ratio)
        b_idx, score = (best[2], best[1]) if best else (None, 0)
        b_row = boq_df.iloc[b_idx] if b_idx is not None else {}
        b_unit = normalize_unit(b_row.get("unit","")) if len(b_row) else ""; q_unit = normalize_unit(q.get("unit",""))
        qty_val = float(q.get("qty",1) or 1); conv_qty, unit_ok = convert_qty(qty_val, q_unit, b_unit) if b_unit else (qty_val, True)
        b_specs = extract_specs(b_row.get("description","")) if len(b_row) else set(); q_specs = extract_specs(q_desc)
        out.append({"quote_row":idx,"boq_ref":b_row.get("item_code",f"BOQ-{b_idx}") if len(b_row) else "UNMATCHED","match_score":round(float(score),1),"match_status":"MATCHED" if score>=threshold else "REVIEW","unit_compatible":unit_ok,"converted_qty":conv_qty,"spec_mismatch_flag":bool(b_specs and q_specs and b_specs!=q_specs)})
    return pd.DataFrame(out)
