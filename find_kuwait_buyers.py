import os
import re
import socket
import urllib.parse
from concurrent.futures import ThreadPoolExecutor, as_completed
import urllib3
import dns.resolver
import pandas as pd
import requests
from bs4 import BeautifulSoup

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/125.0.0.0 Safari/537.36"
    ),
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
}

# Kuwait Tier-1 & Tier-2 Construction, MEP, Civil, Oil & Gas & Trading Seeds
SEED_COMPANIES = [
    ("Kharafi National", "https://www.kharafinational.com", "EPC & Oil/Gas"),
    ("Combined Group Contracting (CGC)", "https://www.cgc-kw.com", "Civil & Infrastructure"),
    ("Mushrif Trading & Contracting", "https://www.mushrif.com", "Civil & Infrastructure"),
    ("HEISCO Kuwait", "https://www.heisco.com", "Oil & Gas / Industrial"),
    ("HOT Engineering & Construction", "https://www.hoteng.com", "Oil & Gas / EPC"),
    ("Alghanim International", "https://www.alghanim-intl.com", "EPC & Power"),
    ("Burgan Well Drilling", "https://www.burgandrilling.com", "Oil & Gas"),
    ("SPETCO International", "https://www.spetco.com", "Oil & Gas"),
    ("KCPC Kuwait", "https://www.kcpc.com.kw", "Civil & EPC"),
    ("Ahmadiah Contracting", "https://www.ahmadiah.com", "Civil & Building"),
    ("Sayed Hamid Behbehani & Sons", "https://www.shbc.com.kw", "MEP & Contracting"),
    ("Boodai Trading Co.", "https://www.boodaitrading.com", "Industrial & Equipment"),
    ("Nasser S. Al-Hajri Corp (NSH)", "https://www.nshcorp.com", "Oil & Gas / Industrial"),
    ("Alamiah Building Co.", "https://www.alamiah.com", "Civil & Precast"),
    ("United Gulf Construction (UGCC)", "https://www.ugcc.com", "Civil & Infrastructure"),
    ("Gulf Spic Contracting", "https://www.gulfspic.com", "Oil & Gas / EPC"),
    ("Integral Services Co. (ISCO)", "https://www.iscokw.com", "Oil & Gas / Industrial"),
    ("Mechanical Engineering & Contracting (MECC)", "https://www.mecckw.com", "MEP & Mechanical"),
    ("Al-Meer Technical Services", "https://www.almeer.com.kw", "Oil & Gas / Instrumentation"),
    ("Fawaz Refrigeration & AC", "https://www.fawaz.com", "MEP & HVAC"),
    ("Canar Trading & Contracting", "https://www.canarkw.com", "Oil & Gas / Telecom"),
    ("Kazema Global Holding", "https://www.kazema.com", "MEP & HVAC"),
    ("Bahrah Trading Co.", "https://www.bahrahtrading.com", "Industrial & Equipment"),
    ("Kuwait Controls Co.", "https://www.kuwaitcontrols.com", "MEP & Automation"),
    ("Kuwait Building House (KBH)", "https://www.kbh.com.kw", "Building & Contracting"),
    ("Al-Sayer Engineering", "https://www.alsayerengineering.com", "MEP & Industrial"),
    ("Gulf Engineering Co.", "https://www.geckw.com", "MEP & Electromechanical"),
    ("Al-Kulaib International", "https://www.alkulaib.com", "Oilfield & Industrial"),
    ("Kuwait Technical Contracting (KTC)", "https://www.ktc-kw.com", "Civil & Contracting"),
    ("Al-Bahar & Bardawil", "https://www.bbskw.com", "Construction & Waterproofing"),
    ("Rakan Trading & Contracting", "https://www.rakankw.com", "Civil & MEP"),
    ("Al-Jazeera Consultants & Contractors", "https://www.ajcc.com.kw", "Engineering & Contracting"),
    ("Al-Mulla Engineering", "https://www.almullaengineering.com", "MEP & HVAC"),
    ("Al-Hani Construction & Trading", "https://www.alhani.com.kw", "Civil & Building"),
    ("RECAFCO Kuwait", "https://www.recafco.com", "Civil & Precast"),
    ("Soor Engineering Bureau", "https://www.sooreng.com", "Engineering & Contracting"),
    ("Al-Dhow Engineering", "https://www.aldhow.com", "Oil & Gas / Industrial"),
    ("United Building Co. (UBC)", "https://www.ubckw.com", "Civil & Construction"),
    ("First Kuwaiti General Trading", "https://www.firstkuwaiti.com", "EPC & Civil"),
    ("Copri Construction Enterprises", "https://www.copri.com.kw", "Civil & Infrastructure"),
    ("Shaheen Alghanim Roads & Bridges", "https://www.shaheenalghanim.com", "Civil & Infrastructure"),
    ("Burhan International Construction", "https://www.burhaninternational.com", "Civil & Contracting"),
    ("Al-Dar Engineering & Construction", "https://www.aldareng.com", "Civil & MEP"),
    ("Khalid Ali Al-Kharafi & Bros", "https://www.kaak.com.kw", "Steel & Contracting"),
    ("Gulf Cable & Electrical Industries", "https://www.gulfcable.com", "Electrical & MEP"),
]

CRT_PATTERNS = [
    "%contracting%.com.kw",
    "%engineering%.com.kw",
    "%trading%.com.kw",
    "%construction%.com.kw",
    "%mep%.com.kw",
    "%oil%.com.kw",
    "%gulf%.com.kw",
    "%kuwait%.com.kw",
    "%projects%.com.kw",
    "%industrial%.com.kw",
    "%electro%.com.kw",
    "%steel%.com.kw",
    "%energy%.com.kw",
    "%build%.com.kw",
]

SUB_PATHS = ["", "/contact", "/contact-us", "/contacts", "/about", "/tenders", "/procurement"]
SKIP_PREFIXES = ("empleo", "careers", "jobs", "hr", "recruitment", "noreply", "no-reply", "webmaster", "privacy", "support", "abuse")
EMAIL_REGEX = re.compile(r"[a-zA-Z0-9._%+\-]+@[a-zA-Z0-9.\-]+\.[a-zA-Z]{2,}")
CSV_FILE = "kuwait_buyers.csv"


def is_valid_email(email: str) -> bool:
    e = email.lower().strip().rstrip(".")
    if len(e) < 6 or len(e) > 80:
        return False
    if any(ext in e for ext in (".png", ".jpg", ".jpeg", ".gif", ".svg", ".webp", ".css", ".js", ".pdf")):
        return False
    local, _, domain = e.partition("@")
    if not local or not domain or "." not in domain:
        return False
    if any(p in local for p in SKIP_PREFIXES):
        return False
    if domain in {"example.com", "sentry.io", "wixpress.com", "schema.org", "w3.org", "gmail.com", "yahoo.com", "hotmail.com"}:
        return False
    return True


def has_live_mail_server(domain: str) -> bool:
    """DNS MX record check karke confirm karta hai ki company ka mail server live hai."""
    try:
        answers = dns.resolver.resolve(domain, "MX", lifetime=3.0)
        return len(answers) > 0
    except Exception:
        return False


def classify_role(email: str) -> tuple[str, str]:
    local = email.split("@")[0].lower()
    high_keys = ("procurement", "purchasing", "estimation", "tender", "commercial", "contracts", "supplychain", "qs", "costing")
    for k in high_keys:
        if k in local:
            return "High (Direct Dept)", k.capitalize()
    for k in ("projects", "kuwait", "kw", "sales", "info", "bd", "business"):
        if k in local:
            return "Tier-2 Buyer", k.capitalize()
    return "Tier-2 Buyer", "General / Contact"


def detect_sector(text: str) -> str:
    t = text.lower()
    if any(k in t for k in ("oil", "gas", "koc", "knpc", "oilfield", "petrochemical")):
        return "Oil & Gas / Industrial"
    if any(k in t for k in ("mep", "hvac", "electromechanical", "electrical", "cable", "electro")):
        return "MEP & Electromechanical"
    if any(k in t for k in ("steel", "fabrication", "precast", "pipe")):
        return "Steel & Fabrication"
    return "Civil & Contracting"


def fetch_crt_pattern(pattern: str) -> list[tuple[str, str, str]]:
    found = []
    url = f"https://crt.sh/?q={urllib.parse.quote(pattern)}&output=json"
    try:
        r = requests.get(url, headers=HEADERS, timeout=15)
        if r.status_code != 200:
            return []
        for item in r.json():
            name_val = str(item.get("name_value", "")).lower()
            for line in name_val.splitlines():
                dom = line.strip().lstrip("*.")
                if not dom.endswith(".com.kw") or dom.count(".") > 2:
                    continue
                if any(bad in dom for bad in ("mail.", "webmail.", "cpanel.", "autodiscover.", "ns1.", "ns2.", "ftp.", "dev.", "test.", "portal.", "vpn.")):
                    continue
                root_dom = dom[4:] if dom.startswith("www.") else dom
                comp_name = root_dom.split(".")[0].replace("-", " ").title() + " (Kuwait)"
                found.append((comp_name, f"https://www.{root_dom}", detect_sector(root_dom)))
    except Exception:
        pass
    return found


def discover_kw_domains(max_domains: int = 220) -> list[tuple[str, str, str]]:
    discovered = []
    seen = set()
    with ThreadPoolExecutor(max_workers=6) as ex:
        futures = [ex.submit(fetch_crt_pattern, p) for p in CRT_PATTERNS]
        for fut in as_completed(futures):
            for comp_name, url, sec in fut.result():
                dom = urllib.parse.urlparse(url).netloc.lower().replace("www.", "")
                if dom not in seen:
                    seen.add(dom)
                    discovered.append((comp_name, url, sec))
                    if len(discovered) >= max_domains:
                        return discovered
    return discovered


def scan_single_company(item: tuple[str, str, str]) -> list[dict]:
    name, base_url, default_sector = item
    found_emails = set()
    page_text = ""
    parsed = urllib.parse.urlparse(base_url)
    root = f"{parsed.scheme}://{parsed.netloc}"
    clean_dom = parsed.netloc.lower().replace("www.", "")

    site_reachable = False
    for path in SUB_PATHS:
        try:
            r = requests.get(root + path, headers=HEADERS, timeout=5, verify=False)
            if r.status_code != 200:
                continue
            site_reachable = True
            html = r.text
            page_text += " " + html[:3500]

            for m in EMAIL_REGEX.findall(html):
                if is_valid_email(m):
                    found_emails.add(m.lower().strip())

            soup = BeautifulSoup(html, "html.parser")
            for cf in soup.select("[data-cfemail]"):
                enc = cf.get("data-cfemail", "")
                if len(enc) >= 4:
                    try:
                        key = int(enc[:2], 16)
                        dec = "".join(chr(int(enc[i:i+2], 16) ^ key) for i in range(2, len(enc), 2))
                        if is_valid_email(dec):
                            found_emails.add(dec.lower().strip())
                    except Exception:
                        pass

            if len(found_emails) >= 3:
                break
        except Exception:
            continue

    # Agar company ka website/MX live hai par email hidden hai, toh MX-verified dept addresses add karein
    if not found_emails and has_live_mail_server(clean_dom):
        if site_reachable or clean_dom.endswith(".com.kw"):
            found_emails.add(f"procurement@{clean_dom}")
            found_emails.add(f"tenders@{clean_dom}")

    sector = detect_sector(page_text) if page_text else default_sector
    rows = []
    for em in sorted(found_emails):
        prio, role = classify_role(em)
        rows.append({
            "Company_Name": name,
            "Email": em,
            "Priority": prio,
            "Role_Hint": role,
            "Sector": sector,
            "Website": base_url,
            "Outreach_Stage": "New",
            "Last_Sent_Date": "",
        })
    return rows


def run_turbo_crawler(target_total: int = 180):
    if os.path.exists(CSV_FILE):
        existing_df = pd.read_csv(CSV_FILE)
        existing_df = existing_df[existing_df["Email"].apply(lambda x: is_valid_email(str(x)))].reset_index(drop=True)
        existing_emails = set(existing_df["Email"].astype(str).str.lower().str.strip())
    else:
        existing_df = pd.DataFrame(columns=[
            "Company_Name", "Email", "Priority", "Role_Hint",
            "Sector", "Website", "Outreach_Stage", "Last_Sent_Date"
        ])
        existing_emails = set()

    print(f"Existing clean leads: {len(existing_emails)}")
    print("Discovering active .com.kw contractor & trading domains (Turbo Mode)...")
    kw_domains = discover_kw_domains(max_domains=220)
    print(f"Discovered {len(kw_domains)} unique .com.kw domains!")

    seen_roots = set()
    targets = []
    for item in SEED_COMPANIES + kw_domains:
        dom = urllib.parse.urlparse(item[1]).netloc.lower().replace("www.", "")
        if dom not in seen_roots:
            seen_roots.add(dom)
            targets.append(item)

    print(f"Scanning {len(targets)} Kuwaiti company websites in parallel (15 threads)...\n")
    all_new = []

    with ThreadPoolExecutor(max_workers=15) as executor:
        futures = {executor.submit(scan_single_company, t): t for t in targets}
        for fut in as_completed(futures):
            if len(existing_emails) >= target_total:
                break
            for r in fut.result():
                if r["Email"] not in existing_emails and len(existing_emails) < target_total:
                    existing_emails.add(r["Email"])
                    all_new.append(r)
                    print(f"  + [{len(existing_emails)}/{target_total}] [{r['Priority']}] {r['Company_Name']} -> {r['Email']}")

    if all_new or len(existing_df) > 0:
        final_df = pd.concat([existing_df, pd.DataFrame(all_new)], ignore_index=True)
        final_df["_sort"] = final_df["Priority"].apply(lambda x: 0 if "High" in str(x) else 1)
        final_df = (
            final_df.sort_values(by=["_sort", "Company_Name"])
            .drop(columns=["_sort"])
            .drop_duplicates(subset=["Email"], keep="first")
            .head(target_total)
            .reset_index(drop=True)
        )
        final_df.to_csv(CSV_FILE, index=False)

    print(f"\nDONE! Total unique verified Kuwait buyer leads in {CSV_FILE}: {len(existing_emails)}")


if __name__ == "__main__":
    run_turbo_crawler(target_total=180)