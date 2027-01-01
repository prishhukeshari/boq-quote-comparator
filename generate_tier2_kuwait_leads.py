from __future__ import annotations

import argparse
import csv
from pathlib import Path

from core.dedupe_leads import dedupe_rows

SEED_SEGMENTS = [
    ("Civil & Structural Subcontractors", "Ahmadi", "EPC / BOQ Leveling"),
    ("MEP & HVAC Contractors", "Hawally", "Tender & Quote Comparison"),
    ("Electrical & Switchgear Vendors", "Shuwaikh Industrial", "L1 Bid & Spec Audit"),
    ("Oilfield Maintenance & Rig Services", "Mina Al Ahmadi", "Compliance & LPO Tracking"),
    ("Instrumentation & SCADA Integrators", "Al Rai", "Vendor Qualification"),
    ("Industrial Coating & Insulation", "Fahaheel", "Subcontract Procurement"),
    ("Heavy Equipment & Crane Rental", "Sabhan", "Rate Card Benchmarking"),
    ("Fire & Safety Systems Contractors", "Sharq", "BOQ & Compliance"),
]

QUERY_TEMPLATES = [
    'site:.com.kw "{segment}" procurement OR tendering',
    'site:.com.kw "{segment}" "estimation" OR "BOQ"',
    '"{segment}" Kuwait "vendor registration" OR "RFQ"',
]


def build_candidate_rows(target_count: int) -> list[dict[str, str]]:
    rows: list[dict[str, str]] = []
    idx = 1
    while len(rows) < target_count:
        for segment, area, pain_point in SEED_SEGMENTS:
            for q_idx, template in enumerate(QUERY_TEMPLATES, start=1):
                if len(rows) >= target_count:
                    break
                rows.append(
                    {
                        "lead_id": f"KWT2-{idx:04d}",
                        "company": "",
                        "domain": "",
                        "email": "",
                        "country": "Kuwait",
                        "city": area,
                        "segment": segment,
                        "pain_point": pain_point,
                        "search_query": template.format(segment=segment),
                        "query_tier": f"Q{q_idx}",
                        "verification_status": "pending_scrape_and_mx",
                    }
                )
                idx += 1
    return rows


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate Tier-2 Kuwait B2B lead harvest queues.")
    parser.add_argument("--count", type=int, default=250, help="Number of candidate queue rows to generate.")
    parser.add_argument("--out", type=Path, default=Path("data/kuwait_tier2_candidates.csv"))
    args = parser.parse_args()

    rows = dedupe_rows(build_candidate_rows(max(1, args.count)))
    args.out.parent.mkdir(parents=True, exist_ok=True)
    fieldnames = [
        "lead_id",
        "company",
        "domain",
        "email",
        "country",
        "city",
        "segment",
        "pain_point",
        "search_query",
        "query_tier",
        "verification_status",
    ]
    with args.out.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

    print(f"Wrote {len(rows)} Tier-2 Kuwait queue rows -> {args.out}")


if __name__ == "__main__":
    main()
