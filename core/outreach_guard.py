from datetime import datetime, timezone
import pandas as pd

BLOCKED_PREFIXES = ("noreply", "no-reply", "mailer-daemon", "postmaster", "abuse", "unsubscribe")

def is_safe_recipient(email: str) -> bool:
    em = str(email or "").strip().lower()
    if "@" not in em or " " in em:
        return False
    local = em.split("@", 1)[0]
    return not any(local.startswith(p) or f".{p}" in local for p in BLOCKED_PREFIXES)

def select_daily_batch(df: pd.DataFrame, daily_limit: int = 6, cooldown_days: int = 3) -> pd.DataFrame:
    if df is None or df.empty:
        return pd.DataFrame()
    work = df.copy()
    email_col = "Email" if "Email" in work.columns else work.columns[0]
    work["_safe"] = work[email_col].apply(is_safe_recipient)
    work = work[work["_safe"]].copy()
    work["Outreach_Stage"] = work.get("Outreach_Stage", "New")
    work["Outreach_Stage"] = work["Outreach_Stage"].fillna("New").replace("", "New")
    today = datetime.now(timezone.utc).date()
    eligible_idx = []
    for idx, row in work.iterrows():
        stage = str(row["Outreach_Stage"]).strip()
        if stage == "New":
            eligible_idx.append(idx)
        elif stage in ("Sent_1", "Sent_2"):
            last_dt = str(row.get("Last_Sent_Date", "") or "").strip()[:10]
            if last_dt:
                try:
                    days = (today - datetime.strptime(last_dt, "%Y-%m-%d").date()).days
                    if days >= cooldown_days:
                        eligible_idx.append(idx)
                except ValueError:
                    pass
    return work.loc[eligible_idx].head(daily_limit).drop(columns=["_safe"])
