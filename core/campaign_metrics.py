import pandas as pd

def summarize_outreach_funnel(df: pd.DataFrame) -> dict:
    if df is None or df.empty:
        return {"total_leads": 0, "new": 0, "sent_1": 0, "sent_2": 0, "completed": 0, "replied": 0}
    stages = df.get("Outreach_Stage", pd.Series(dtype=str)).fillna("New").astype(str).str.strip()
    counts = stages.value_counts().to_dict()
    return {
        "total_leads": int(len(df)),
        "new": int(counts.get("New", 0)),
        "sent_1": int(counts.get("Sent_1", 0)),
        "sent_2": int(counts.get("Sent_2", 0)),
        "completed": int(counts.get("Completed", 0)),
        "replied": int(counts.get("Replied", 0)),
    }
