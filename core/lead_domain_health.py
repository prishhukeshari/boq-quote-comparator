import pandas as pd

def summarize_domains(df: pd.DataFrame, top_n: int = 10) -> pd.DataFrame:
    if df is None or df.empty:
        return pd.DataFrame(columns=["domain", "leads"])
    col = "Email" if "Email" in df.columns else df.columns[0]
    domains = df[col].astype(str).str.lower().apply(lambda e: e.split("@")[-1].strip() if "@" in e else "")
    domains = domains[domains != ""]
    vc = domains.value_counts().head(int(top_n)).reset_index()
    vc.columns = ["domain", "leads"]
    return vc
