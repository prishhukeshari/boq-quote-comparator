import json
from datetime import datetime, timezone

def build_alert_payload(tender_id: str, kpis: dict, high_risk_count: int) -> dict:
    return {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "tender_id": tender_id,
        "high_risk_flags": int(high_risk_count),
        "total_quoted": kpis.get("total_quoted", 0.0),
        "best_value_supplier": kpis.get("best_value_supplier", "N/A"),
        "summary": f"Tender {tender_id}: {high_risk_count} risk flags | Best value: {kpis.get('best_value_supplier', 'N/A')}",
        "json_preview": json.dumps(kpis),
    }
