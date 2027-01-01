import pandas as pd

def sample_gcc_tender() -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    boq = pd.DataFrame([
        {"item_code": "BOQ-1", "description": "MV Cable 11kV 3x185mm2 IEC", "unit": "M", "qty": 200},
        {"item_code": "BOQ-2", "description": "Carbon Steel Pipe DN100 ASTM A106", "unit": "M", "qty": 150},
    ])
    quotes = pd.DataFrame([
        {"item_id": "BOQ-1", "supplier": "Gulf Cable", "description": "11kV Cable IEC", "unit": "M", "qty": 200, "unit_rate": 18.5},
        {"item_id": "BOQ-1", "supplier": "Al-Noor MEP", "description": "11kV Cable IEC", "unit": "M", "qty": 200, "unit_rate": 19.2},
        {"item_id": "BOQ-2", "supplier": "Gulf Cable", "description": "Pipe DN100 ASTM A106", "unit": "M", "qty": 150, "unit_rate": 12.0},
    ])
    offers = pd.DataFrame([
        {"supplier": "Gulf Cable", "base_price": 5500, "discount_pct": 5, "payment_days": 45, "warranty_months": 24, "delivery_weeks": 3, "validity_days": 45},
        {"supplier": "Al-Noor MEP", "base_price": 5800, "discount_pct": 2, "payment_days": 30, "warranty_months": 12, "delivery_weeks": 5, "validity_days": 30},
    ])
    return boq, quotes, offers
