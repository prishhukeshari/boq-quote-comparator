import pandas as pd

GCC_MARKETS = (
    ("kuwait", ".kw", "Kuwait"),
    ("oman", ".om", "Oman"),
    ("bahrain", ".bh", "Bahrain"),
    ("saudi", ".sa", "Saudi_Arabia"),
    ("uae", ".ae", "UAE"),
    ("emirates", ".ae", "UAE"),
    ("qatar", ".qa", "Qatar"),
)

def tag_gcc_market(df: pd.DataFrame) -> pd.DataFrame:
    if df is None or df.empty:
        return pd.DataFrame()
    out = df.copy()
    email_col = "Email" if "Email" in out.columns else out.columns[0]
    markets = []
    for em in out[email_col].astype(str).str.lower():
        domain = em.split("@")[-1] if "@" in em else ""
        parts = domain.split(".")
        tld = f".{parts[-1]}" if parts else ""
        second_level = f".{parts[-2]}" if len(parts) >= 2 else ""
        matched = "GCC_Other"
        for keyword, cc_tld, market in GCC_MARKETS:
            if domain.endswith(cc_tld) or tld == cc_tld or second_level == cc_tld or keyword in domain:
                matched = market
                break
        markets.append(matched)
    out["Market"] = markets
    return out
