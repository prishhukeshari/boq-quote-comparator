import pandas as pd

def summarize_qa_log(qa_df: pd.DataFrame) -> dict:
    if qa_df is None or qa_df.empty:
        return {"total_queries": 0, "open_queries": 0, "answered_pct": 100.0}
    status = qa_df.get("status", pd.Series("OPEN", index=qa_df.index)).astype(str).str.upper()
    total = int(len(qa_df))
    answered = int((status == "ANSWERED").sum())
    return {"total_queries": total, "open_queries": total - answered, "answered_pct": round((answered / total) * 100.0, 2)}
