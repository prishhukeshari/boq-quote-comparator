import pandas as pd
from core.reply_classifier import classify_reply_text

def tag_replies_dataframe(replies_df: pd.DataFrame, text_col: str = "reply_text") -> pd.DataFrame:
    if replies_df is None or replies_df.empty:
        return pd.DataFrame(columns=[text_col, "crm_tag"])
    out = replies_df.copy()
    col = text_col if text_col in out.columns else out.columns[0]
    out["crm_tag"] = out[col].astype(str).apply(classify_reply_text)
    return out
