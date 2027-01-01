from datetime import datetime, timezone

def build_bundle_metadata(bundle_name: str, phase_max: int = 1535, author: str = "Priyansh") -> dict:
    return {
        "bundle": str(bundle_name),
        "phase_max": int(phase_max),
        "author": str(author),
        "generated_utc": datetime.now(timezone.utc).isoformat(),
    }
