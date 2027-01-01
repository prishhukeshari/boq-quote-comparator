from pathlib import Path
import pandas as pd

def export_intelligence_workbook(result: dict, output_path: str | Path = "exports/BOQ_Intelligence_Report.xlsx") -> Path:
    out = Path(output_path)
    out.parent.mkdir(parents=True, exist_ok=True)
    with pd.ExcelWriter(out, engine="openpyxl") as writer:
        pd.DataFrame([result.get("kpis", {})]).to_excel(writer, sheet_name="Executive_KPIs", index=False)
        for name, key in [("BOQ_Matches", "matches"), ("Commercial_Eval", "evaluated"), ("Price_Benchmarks", "benchmarks"), ("Negotiation_Playbook", "playbook")]:
            df = result.get(key)
            if isinstance(df, pd.DataFrame) and not df.empty:
                df.to_excel(writer, sheet_name=name, index=False)
        split = result.get("split", {})
        pd.DataFrame([{"single_best_supplier": split.get("single_best_supplier"), "single_cost": split.get("single_cost"), "split_cost": split.get("split_cost"), "estimated_savings": split.get("estimated_savings"), "moq_satisfied": split.get("moq_satisfied")}]).to_excel(writer, sheet_name="Split_Optimization", index=False)
    return out
