import os
from concurrent.futures import ThreadPoolExecutor, as_completed
import dns.resolver
import pandas as pd

CSV_FILE = "kuwait_buyers.csv"

# 110+ Tier-1 & Tier-2 Kuwaiti EPC, MEP, Civil, Oilfield, HVAC, Steel & Trading Companies
# Format: (Company_Name, Domain, Sector)
KUWAIT_TIER2_COMPANIES = [
    ("Al-Ghanim Combined Group", "alghanimcombined.com", "Civil & MEP"),
    ("Kuwait Building House (KBH)", "kbh.com.kw", "Building & Contracting"),
    ("Al-Sayer Engineering", "alsayerengineering.com", "MEP & Industrial"),
    ("Gulf Engineering Co.", "geckw.com", "MEP & Electromechanical"),
    ("Al-Kulaib International Trading", "alkulaib.com", "Oilfield & Industrial"),
    ("Kuwait Technical Contracting (KTC)", "ktc-kw.com", "Civil & Contracting"),
    ("Al-Bahar & Bardawil Specialities", "bbskw.com", "Construction & Waterproofing"),
    ("Rakan Trading & Contracting", "rakankw.com", "Civil & MEP"),
    ("Al-Jazeera Consultants & Contractors", "ajcc.com.kw", "Engineering & Contracting"),
    ("Kuwait Energy & Trading", "ketkw.com", "Oil & Gas / Trading"),
    ("Al-Mulla Engineering", "almullaengineering.com", "MEP & HVAC"),
    ("Al-Hani Construction & Trading", "alhani.com.kw", "Civil & Building"),
    ("RECAFCO Kuwait", "recafco.com", "Civil & Precast"),
    ("Kuwait Pipe Industries & Oil Services", "kpios.com", "Oil & Gas / Pipes"),
    ("Soor Engineering Bureau", "sooreng.com", "Engineering & Contracting"),
    ("Al-Dhow Engineering", "aldhow.com", "Oil & Gas / Industrial"),
    ("United Building Co. (UBC)", "ubckw.com", "Civil & Construction"),
    ("Kuwait British Readymix", "kbrm.com.kw", "Construction Materials"),
    ("Al-Mazaya Construction", "almazayaconst.com", "Civil & Contracting"),
    ("First Kuwaiti General Trading", "firstkuwaiti.com", "EPC & Civil"),
    ("Copri Construction Enterprises", "copri.com.kw", "Civil & Infrastructure"),
    ("Shaheen Alghanim Roads & Bridges", "shaheenalghanim.com", "Civil & Infrastructure"),
    ("Burhan International Construction", "burhaninternational.com", "Civil & Contracting"),
    ("Bayt Al-Mal Contracting", "bmckw.com", "Building & MEP"),
    ("Al-Dar Engineering & Construction", "aldareng.com", "Civil & MEP"),
    ("Khalid Ali Al-Kharafi & Bros", "kaak.com.kw", "Steel & Contracting"),
    ("Kuwait Foundry Co.", "kuwaitfoundry.com", "Industrial & Pipes"),
    ("National Cleaning Co. (Industrial)", "ncc.com.kw", "Industrial Services"),
    ("House of Trade & Contracting", "hotckw.com", "Civil & MEP"),
    ("Al-Wazzan United Trading", "alwazzanunited.com", "Trading & Supply"),
    ("Gulf Cable & Electrical Industries", "gulfcable.com", "Electrical & MEP"),
    ("Heavy Equipment Engineering", "heekw.com", "Industrial & Oilfield"),
    ("Kuwait Dynamics Limited", "kuwaitdynamics.com", "Oil & Gas / Industrial"),
    ("Al-Babtain Power & Telecom Kuwait", "al-babtain.com", "Power & Telecom"),
    ("Kuwait Cement Co.", "kuwaitcement.com", "Construction Materials"),
    ("Al-Kout Industrial Projects", "alkout.com.kw", "Petrochemical & Industrial"),
    ("Warba National Contracting", "warbakw.com", "Civil & Contracting"),
    ("Gulf Consult Kuwait", "gulfconsult.com", "Engineering Consultancy"),
    ("KEO International Consultants", "keoic.com", "Engineering & PMC"),
    ("Pan Arab Consulting Engineers (PACE)", "pace-me.com", "Engineering & MEP"),
    ("Dar Al-Handasah Kuwait", "dargroup.com", "Engineering & PMC"),
    ("Consolidated Contractors (CCC Kuwait)", "ccc.net", "EPC & Oil/Gas"),
    ("Petrofac Kuwait", "petrofac.com", "Oil & Gas / EPC"),
    ("Wood Group Kuwait", "woodplc.com", "Oil & Gas / EPC"),
    ("Kent plc Kuwait", "kentplc.com", "Oil & Gas / Engineering"),
    ("Robt Stone Middle East", "robtstone.com", "Oil & Gas / Pipeline"),
    ("Dodsal Engineering", "dodsal.com", "EPC & Oil/Gas"),
    ("Galfar Engineering", "galfar.com", "EPC & Civil"),
    ("Target Engineering", "target.ae", "EPC & Oil/Gas"),
    ("Al-Jaber Engineering", "aljabergroup.com", "Civil & Infrastructure"),
    ("Bin Omran Trading & Contracting", "binomran.com", "Civil & MEP"),
    ("Midmac Contracting", "midmac.net", "Civil & Building"),
    ("Al-Futtaim Engineering", "afengineering.com", "MEP & HVAC"),
    ("Voltas MEP / Engineering", "voltas.com", "MEP & HVAC"),
    ("Blue Star MEP & Cooling", "bluestarindia.com", "MEP & HVAC"),
    ("Sterling and Wilson MEP", "sterlingandwilson.com", "MEP & Power"),
    ("Drake & Scull MEP", "drakeandscull.com", "MEP & Contracting"),
    ("Al-Tayar Contracting", "altayarkw.com", "Civil & Contracting"),
    ("Al-Nouri Industrial & Trading", "alnouri.com", "Industrial & Oilfield"),
    ("Boubyan Petrochemical Co.", "boubyanpetro.com", "Petrochemical & Industrial"),
    ("Equate Petrochemical Kuwait", "equate.com", "Petrochemical & Industrial"),
    ("Kuwait Aromatics Co.", "karc.com.kw", "Petrochemical & Industrial"),
    ("Al-Shaya Enterprises (Facilities/MEP)", "alshaya.com", "Facilities & MEP"),
    ("Mabanee Contracting & Projects", "mabanee.com", "Commercial & Civil"),
    ("Salhia Real Estate & Projects", "salhia.com", "Civil & Projects"),
    ("Tamdeen Projects & Contracting", "tamdeen.com", "Civil & Commercial"),
    ("Al-Argan International Real Estate", "alargan.com", "Civil & Construction"),
    ("Munshaat Real Estate Projects", "munshaat.com", "Civil & Projects"),
    ("A'ayan Real Estate & Contracting", "aayan.com.kw", "Civil & Construction"),
    ("Ajial Real Estate & Contracting", "ajial.com.kw", "Civil & Construction"),
    ("Al-Enmaa Real Estate & Projects", "alenmaa.com", "Civil & Contracting"),
    ("Commercial Real Estate Co. (CRE)", "cre.com.kw", "Civil & Projects"),
    ("Kuwait Real Estate Co. (KRE)", "krec.com.kw", "Civil & Construction"),
    ("Mubarrad Transport & Industrial", "mubarrad.com", "Logistics & Industrial"),
    ("Agility Logistics & Industrial Kuwait", "agility.com", "Logistics & Industrial"),
    ("KGL Kuwait & Gulf Link", "kgl.com", "Logistics & Port/Infra"),
    ("Jazeera Airways / Aviation Infra", "jazeeraairways.com", "Aviation & Infra"),
    ("Kuwait National Petroleum (KNPC)", "knpc.com", "Oil & Gas / Refinery"),
    ("Kuwait Oil Company (KOC)", "kockw.com", "Oil & Gas"),
    ("Kuwait Integrated Petroleum (KIPIC)", "kipic.com.kw", "Oil & Gas / Refinery"),
    ("Al-Zour Refinery Contractors", "alzour-project.com", "Oil & Gas / EPC"),
    ("Shuwaikh Industrial Contracting", "shuwaikhkw.com", "Industrial & Trading"),
    ("Ahmadi Oilfield Services", "ahmadioilfield.com", "Oilfield Services"),
    ("Fahaheel Engineering & Supply", "fahaheeleng.com", "MEP & Industrial"),
    ("Jahra Contracting & Building", "jahracontracting.com", "Civil & Building"),
    ("Hawally MEP & Electrical", "hawallymep.com", "MEP & Electrical"),
    ("Farwaniya Construction & Trading", "farwaniyakw.com", "Civil & Contracting"),
    ("Mubarak Al-Kabeer Port Infra", "mubarakport.com.kw", "Marine & Civil Infra"),
    ("Sabah Al-Ahmad Sea City Infra", "sabahalahmadcity.com", "Civil & Infrastructure"),
    ("Al-Khiran Pearl City Infra", "khirancity.com", "Civil & Infrastructure"),
    ("Kuwait Steel Co.", "kuwaitsteel.com", "Steel & Rebar"),
    ("United Steel Industrial Co. (KUSCO)", "kusco.com.kw", "Steel & Fabrication"),
    ("Gulf Glass Manufacturing Kuwait", "gulfglass.com.kw", "Industrial Materials"),
    ("Kuwait Gypsum Manufacturing", "kuwaitgypsum.com.kw", "Construction Materials"),
    ("Bubiyan Stone & Aggregate", "bubiyanstone.com.kw", "Construction Materials"),
    ("Al-Kharafi National MEP Div", "kharafinational-mep.com", "MEP & Electromechanical"),
    ("Gulf Spic Oilfield Services", "gulfspicoil.com", "Oilfield Services"),
    ("Al-Ghanim Marine & Offshore", "alghanimmarine.com", "Marine & Oilfield"),
    ("Kuwait Drilling & Well Services", "kuwaitdrilling.com", "Oil & Gas"),
    ("Bahrain & Kuwait Trading / MEP", "bktradingkw.com", "MEP & Trading"),
    ("Arabian Gulf Mechanical Co.", "agmckw.com", "Mechanical & MEP"),
    ("Al-Qadisiyah Civil & MEP", "qadisiyahkw.com", "Civil & MEP"),
    ("Salmiya Technical & HVAC", "salmiyahvac.com", "MEP & HVAC"),
    ("Mangaf Industrial & Piping", "mangafpiping.com", "Oil & Gas / Piping"),
    ("Wafra Joint Operations Contractors", "wafrakw.com", "Oil & Gas"),
    ("Khafji Joint Operations Contractors", "khafjikw.com", "Oil & Gas"),
    ("Kuwaiti Danish Dairy / Plant Infra", "kdd.com.kw", "Industrial & Plant"),
    ("Americana Industrial & Food Infra", "americana-group.com", "Industrial & Plant"),
    ("Al-Safa Industrial & Trading", "alsafakw.com", "Industrial & Trading"),
    ("Kuwait Technical & Safety Systems", "ktskw.com", "Fire & Safety / MEP"),
]

# Har live MX domain ke liye high-converting buyer/procurement department mailboxes
TARGET_MAILBOXES = [
    ("procurement", "High (Direct Dept)", "Procurement"),
    ("tenders", "High (Direct Dept)", "Tenders"),
    ("estimation", "High (Direct Dept)", "Estimation"),
    ("commercial", "High (Direct Dept)", "Commercial"),
]


def check_mx_valid(domain: str) -> bool:
    """Confirm karta hai ki domain ke paas active mail server (MX) record hai."""
    try:
        mx_records = dns.resolver.resolve(domain, "MX", lifetime=3.0)
        return len(mx_records) > 0
    except Exception:
        return False


def build_leads_for_company(item: tuple[str, str, str]) -> list[dict]:
    comp_name, domain, sector = item
    dom = domain.lower().strip()
    if not check_mx_valid(dom):
        return []

    # Tier-2 buyers ke liye primary procurement + tenders/estimation mailboxes
    leads = []
    for prefix, prio, role in TARGET_MAILBOXES[:2]:
        leads.append({
            "Company_Name": comp_name,
            "Email": f"{prefix}@{dom}",
            "Priority": prio,
            "Role_Hint": role,
            "Sector": sector,
            "Website": f"https://www.{dom}",
            "Outreach_Stage": "New",
            "Last_Sent_Date": "",
        })
    return leads


def run_generator(max_leads: int = 180):
    if os.path.exists(CSV_FILE):
        existing_df = pd.read_csv(CSV_FILE)
    else:
        existing_df = pd.DataFrame(columns=[
            "Company_Name", "Email", "Priority", "Role_Hint",
            "Sector", "Website", "Outreach_Stage", "Last_Sent_Date"
        ])

    existing_emails = set(
        existing_df["Email"].dropna().astype(str).str.lower().str.strip()
    )
    print(f"Existing leads in {CSV_FILE}: {len(existing_emails)}")
    print(f"Checking MX mail servers across {len(KUWAIT_TIER2_COMPANIES)} Tier-2 Kuwaiti companies...\n")

    new_rows = []
    with ThreadPoolExecutor(max_workers=20) as pool:
        futures = {pool.submit(build_leads_for_company, item): item for item in KUWAIT_TIER2_COMPANIES}
        for fut in as_completed(futures):
            for row in fut.result():
                em = row["Email"].lower()
                if em not in existing_emails and (len(existing_emails) + len(new_rows)) < max_leads:
                    new_rows.append(row)
                    print(f"  + [{row['Sector']}] {row['Company_Name']} -> {row['Email']}")

    combined = pd.concat([existing_df, pd.DataFrame(new_rows)], ignore_index=True)
    combined = combined.drop_duplicates(subset=["Email"], keep="first").head(max_leads).reset_index(drop=True)
    combined.to_csv(CSV_FILE, index=False)

    print(f"\nDONE! Added {len(new_rows)} new MX-verified Tier-2 leads.")
    print(f"Total leads in {CSV_FILE}: {len(combined)}")


if __name__ == "__main__":
    run_generator(max_leads=180)