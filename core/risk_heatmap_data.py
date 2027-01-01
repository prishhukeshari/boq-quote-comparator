import pandas as pd

def build_risk_matrix(anomalies_df: pd.DataFrame, compliance_df: pd.DataFrame) -> pd.DataFrame:
    a = anomalies_df.groupby("supplier").size().rename("anomaly_rows") if anomalies_df is not None and not anomalies_df.empty else pd.Series(dtype=int)
    c = (~compliance_df["compliant"]).groupby(compliance_df["supplier"]).sum().rename("compliance_issues") if compliance_df is not None and not compliance_df.empty else pd.Series(dtype=int)
    out = pd.concat([a, c], axis=1).fillna(0).astype(int).reset_index().rename(columns={"index": "supplier"})
    out["risk_total"] = out.get("anomaly_rows", 0) + out.get("compliance_issues", 0)
    return out.sort_values("risk_total", ascending=False).reset_index(drop=True)
