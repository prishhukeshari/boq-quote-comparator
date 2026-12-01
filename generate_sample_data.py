import os
import pandas as pd

os.makedirs("sample_data", exist_ok=True)

# 1. Master BOQ (Aapka internal estimate)
master_boq = pd.DataFrame([
    {"Item_Code": "BOQ-01", "Description": "TMT Steel Bars Fe550D (12mm)", "Unit": "MT", "Qty": 25, "Estimated_Rate": 58000, "GST_Percent": 18},
    {"Item_Code": "BOQ-02", "Description": "PVC Conduit Pipes (25mm Heavy)", "Unit": "Meter", "Qty": 1200, "Estimated_Rate": 45, "GST_Percent": 18},
    {"Item_Code": "BOQ-03", "Description": "Copper Armoured Cable 4C x 16sqmm", "Unit": "Meter", "Qty": 500, "Estimated_Rate": 620, "GST_Percent": 18},
    {"Item_Code": "BOQ-04", "Description": "LED Highbay Light 150W IP65", "Unit": "Nos", "Qty": 40, "Estimated_Rate": 4200, "GST_Percent": 18},
    {"Item_Code": "BOQ-05", "Description": "Marine Plywood 19mm BWP Grade", "Unit": "Sqft", "Qty": 800, "Estimated_Rate": 115, "GST_Percent": 18},
])
master_boq.to_excel("sample_data/master_boq.xlsx", index=False)

# 2. Supplier Quotes (Har supplier ka alag rate aur delivery timeline)
suppliers = {
    "Sharma_Infra_Traders": [57200, 44, 635, 4100, 118],
    "Bharat_Build_Supply":  [58500, 41, 595, 4350, 110],
    "Apex_Industrial_Mart": [56800, 46, 610, 3950, 120],
}

for supplier_name, rates in suppliers.items():
    df = master_boq[["Item_Code", "Description", "Unit", "Qty"]].copy()
    df["Quoted_Rate"] = rates
    df["GST_Percent"] = 18
    df.to_excel(f"sample_data/quote_{supplier_name}.xlsx", index=False)

print("Done! 'sample_data' folder mein Master BOQ aur 3 Supplier Quotes ban gaye hain.")