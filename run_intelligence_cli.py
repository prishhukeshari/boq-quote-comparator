import pandas as pd
from core.anomaly_detector import detect_boq_anomalies
from core.excel_exporter import export_intelligence_workbook
from core.pipeline_runner import run_intelligence_pipeline
from core.supplier_scorecard import score_suppliers

def main():
    boq = pd.DataFrame([{"item_code": "BOQ-1", "description": "MV Cable 11kV IEC", "unit": "M", "qty": 100}])
    quotes = pd.DataFrame([
        {"item_id": "1", "supplier": "Gulf Cable", "description": "11kV Cable IEC", "unit": "M", "qty": 100, "unit_rate": 18.5},
        {"item_id": "1", "supplier": "Al-Noor MEP", "description": "11kV Cable IEC", "unit": "M", "qty": 100, "unit_rate": 11.0},
    ])
    offers = pd.DataFrame([
        {"supplier": "Gulf Cable", "base_price": 1850, "payment_days": 45, "warranty_months": 24, "delivery_weeks": 3},
        {"supplier": "Al-Noor MEP", "base_price": 1100, "payment_days": 30, "warranty_months": 12, "delivery_weeks": 5},
    ])
    res = run_intelligence_pipeline(boq, quotes, offers, currency="KWD")
    anom = detect_boq_anomalies(quotes)
    sc = score_suppliers(quotes, anom)
    out = export_intelligence_workbook(res, "exports/CLI_Intelligence_Report.xlsx")
    print("KPIs:", res["kpis"])
    print("Scorecard rows:", len(sc), "| Report:", out)

if __name__ == "__main__":
    main()
