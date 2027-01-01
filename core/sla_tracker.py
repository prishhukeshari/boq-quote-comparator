from datetime import datetime, timezone
import pandas as pd

def compute_turnaround_sla(events_df: pd.DataFrame, target_hours: float = 24.0) -> pd.DataFrame:
    if events_df is None or events_df.empty:
        return pd.DataFrame(columns=["tender_id", "hours_elapsed", "sla_status"])
    now = datetime.now(timezone.utc)
    rows = []
    for _, r in events_df.iterrows():
        raw_ts = str(r.get("created_at", "") or "")
        hours = 0.0
        if raw_ts:
            try:
                dt = datetime.fromisoformat(raw_ts.replace("Z", "+00:00"))
                if dt.tzinfo is None:
                    dt = dt.replace(tzinfo=timezone.utc)
                hours = round((now - dt).total_seconds() / 3600.0, 2)
            except ValueError:
                hours = 0.0
        status = "BREACHED" if hours > target_hours else "ON_TRACK"
        rows.append({"tender_id": r.get("tender_id", ""), "hours_elapsed": hours, "sla_status": status})
    return pd.DataFrame(rows)
