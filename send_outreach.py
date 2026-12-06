import os
import smtplib
import time
import random
from datetime import datetime, timezone
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
import pandas as pd

CSV_FILE = "kuwait_buyers.csv"
DAILY_LIMIT = 6  # Safe daily volume (5-7 emails/day) for high inbox placement
SENDER_NAME = os.getenv("SENDER_NAME", "Keshav")
GMAIL_USER = os.getenv("GMAIL_USER", "")
GMAIL_APP_PASSWORD = os.getenv("GMAIL_APP_PASSWORD", "").replace(" ", "")

SKIP_PREFIXES = ("empleo", "careers", "jobs", "hr", "recruitment", "noreply", "no-reply", "webmaster", "privacy", "support")


def is_clean_target(email: str) -> bool:
    local = email.split("@")[0].lower().strip()
    return not any(p in local for p in SKIP_PREFIXES)


def build_email_content(stage: str, company: str, sector: str, role_hint: str) -> tuple[str, str]:
    sector_clean = sector if sector and str(sector) != "nan" else "EPC & Contracting"
    clean_comp = company.replace("(Kuwait)", "").strip()
    greeting = (
        f"Hi {clean_comp} Procurement & Estimation Team,"
        if role_hint in ("General / Contact", "Info", "Sales")
        else f"Hi {clean_comp} {role_hint} Team,"
    )

    if stage == "New":
        subject = f"Quick question on tender BOQ comparisons — {clean_comp}"
        body = f"""{greeting}

I noticed {clean_comp} handles multi-vendor {sector_clean} packages in Kuwait, where comparing messy Excel BOQs and supplier PDFs against internal estimates can easily eat up hours every week.

I built a workflow specifically for {sector_clean} teams that turns raw BOQs and mixed supplier quotes (Excel/PDF) into a management-ready 4-Sheet Comparative Statement in minutes—complete with:
• L1/L2/L3 vendor rankings & split-order PO savings
• Automatic red-flag alerts (abnormally low rates, over-budget quotes, missing items)
• Commercial terms comparison (delivery, payment terms, validity)

If you have an older or closed BOQ and 2–3 supplier quotes handy, I'd be happy to run a free sample Comparative Statement on it so you can see the exact Excel output with zero obligation.

Worth sending over a quick sample?

Best regards,
{SENDER_NAME}
BOQ & Tender Automation Specialist"""

    elif stage == "Sent_1":
        subject = f"Re: Quick question on tender BOQ comparisons — {clean_comp}"
        body = f"""{greeting}

Bumping this up briefly in case active tender evaluations kept your team tied up this week.

Most commercial and estimation teams we speak with lose time in two spots: re-formatting non-standard supplier sheets/PDFs, and catching sneaky low-rate typos or missing line items before POs go out.

Happy to test this on one past package for {clean_comp} and send you the formatted Excel workbook to review. Should I share a sample first?

Best,
{SENDER_NAME}"""

    else:
        subject = f"Closing the loop — {clean_comp} BOQ workflow"
        body = f"""{greeting}

I won't crowd your inbox further. If BOQ and supplier quote comparison isn't a bottleneck for {clean_comp} right now, no worries at all.

If you ever want an extra pair of hands to speed up tender evaluations during peak bid cycles, just reply "sample" and I'll send one over.

Wishing your team a smooth run ahead.

Best regards,
{SENDER_NAME}"""

    return subject, body


def send_smtp_email(server: smtplib.SMTP, to_email: str, subject: str, body: str):
    msg = MIMEMultipart("alternative")
    msg["From"] = f"{SENDER_NAME} <{GMAIL_USER}>"
    msg["To"] = to_email
    msg["Subject"] = subject
    msg.attach(MIMEText(body, "plain", "utf-8"))
    server.sendmail(GMAIL_USER, [to_email], msg.as_string())


def run_daily_outreach():
    if not os.path.exists(CSV_FILE):
        print(f"{CSV_FILE} not found.")
        return

    df = pd.read_csv(CSV_FILE)
    if df.empty:
        print("Lead list is empty.")
        return

    for col in ("Outreach_Stage", "Last_Sent_Date"):
        if col not in df.columns:
            df[col] = ""
    df["Outreach_Stage"] = df["Outreach_Stage"].fillna("New").replace("", "New")
    df["Last_Sent_Date"] = df["Last_Sent_Date"].fillna("")

    today = datetime.now(timezone.utc).date()
    today_str = today.strftime("%Y-%m-%d")

    candidates = []
    for idx, row in df.iterrows():
        email = str(row["Email"]).strip()
        if "@" not in email or not is_clean_target(email):
            continue

        stage = str(row["Outreach_Stage"]).strip()
        last_dt_str = str(row["Last_Sent_Date"]).strip()

        if stage == "New":
            candidates.append((1, idx))
        elif stage in ("Sent_1", "Sent_2") and last_dt_str:
            try:
                last_dt = datetime.strptime(last_dt_str[:10], "%Y-%m-%d").date()
                days_passed = (today - last_dt).days
                if stage == "Sent_1" and days_passed >= 3:
                    candidates.append((0, idx))
                elif stage == "Sent_2" and days_passed >= 4:
                    candidates.append((0, idx))
            except ValueError:
                pass

    candidates.sort(key=lambda x: x[0])
    to_send = [idx for _, idx in candidates[:DAILY_LIMIT]]

    if not to_send:
        print("No leads eligible to send today.")
        return

    if not GMAIL_USER or not GMAIL_APP_PASSWORD:
        print("DRY RUN (Secrets not set). Today's 6 scheduled emails:")
        for idx in to_send:
            r = df.loc[idx]
            subj, _ = build_email_content(r["Outreach_Stage"], r["Company_Name"], r.get("Sector", ""), r.get("Role_Hint", ""))
            print(f"  -> [{r['Outreach_Stage']}] {r['Email']} | {subj}")
        return

    sent_count = 0
    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
        server.login(GMAIL_USER, GMAIL_APP_PASSWORD)
        for idx in to_send:
            row = df.loc[idx]
            email = str(row["Email"]).strip()
            stage = str(row["Outreach_Stage"]).strip()
            subj, body = build_email_content(
                stage,
                str(row["Company_Name"]),
                str(row.get("Sector", "EPC & Contracting")),
                str(row.get("Role_Hint", "General / Contact")),
            )
            try:
                send_smtp_email(server, email, subj, body)
                next_stage = "Sent_1" if stage == "New" else ("Sent_2" if stage == "Sent_1" else "Completed")
                df.at[idx, "Outreach_Stage"] = next_stage
                df.at[idx, "Last_Sent_Date"] = today_str
                sent_count += 1
                print(f"Sent [{stage} -> {next_stage}] to {email}")
                time.sleep(random.randint(15, 30))
            except Exception as e:
                print(f"Failed to send to {email}: {e}")

    df.to_csv(CSV_FILE, index=False)
    print(f"\nCompleted daily batch: {sent_count} emails sent and saved to {CSV_FILE}.")


if __name__ == "__main__":
    run_daily_outreach()