from datetime import datetime, timezone

def build_erp_webhook(event_type: str, tender_id: str, payload: dict) -> dict:
    return {
        "event": str(event_type),
        "tender_id": str(tender_id),
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "data": payload or {},
    }
