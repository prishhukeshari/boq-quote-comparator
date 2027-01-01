from datetime import datetime, timedelta, timezone
import pandas as pd

def build_follow_up_queue(df: pd.DataFrame, stage_1_days: int = 3, stage_2_days: int = 4) -> pd.DataFrame:
    if df is None or df.empty:
        return pd.DataFrame(columns=["Email", "Company_Name", "Current_Stage", "Next_Stage", "Due_Date"])
    today = datetime.now(timezone.utc).date()
    rows = []
    for _, r in df.iterrows():
        stage = str(r.get("Outreach_Stage", "New") or "New").strip()
        last_str = str(r.get("Last_Sent_Date", "") or "").strip()[:10]
        if stage == "New":
            rows.append({"Email": r.get("Email", ""), "Company_Name": r.get("Company_Name", ""), "Current_Stage": stage, "Next_Stage": "Sent_1", "Due_Date": today.isoformat()})
        elif last_str:
            try:
                last_dt = datetime.strptime(last_str, "%Y-%m-%d").date()
                if stage == "Sent_1":
                    due = last_dt + timedelta(days=stage_1_days)
                    rows.append({"Email": r.get("Email", ""), "Company_Name": r.get("Company_Name", ""), "Current_Stage": stage, "Next_Stage": "Sent_2", "Due_Date": due.isoformat()})
                elif stage == "Sent_2":
                    due = last_dt + timedelta(days=stage_2_days)
                    rows.append({"Email": r.get("Email", ""), "Company_Name": r.get("Company_Name", ""), "Current_Stage": stage, "Next_Stage": "Completed", "Due_Date": due.isoformat()})
            except ValueError:
                pass
    return pd.DataFrame(rows)
