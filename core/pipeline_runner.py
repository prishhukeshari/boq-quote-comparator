import pandas as pd
from core.boq_matcher import match_quotes_to_boq
from core.commercial_eval import evaluate_commercial_offers
from core.dashboard_views import build_executive_kpis
from core.negotiation_ai import generate_negotiation_playbook
from core.price_history import PriceHistoryEngine
from core.split_optimizer import optimize_split_order

def run_intelligence_pipeline(boq_df: pd.DataFrame, quotes_df: pd.DataFrame, offers_df: pd.DataFrame, currency: str = "KWD", min_order_value: float = 0.0) -> dict:
    db = PriceHistoryEngine()
    matches = match_quotes_to_boq(boq_df, quotes_df) if not boq_df.empty and not quotes_df.empty else pd.DataFrame()
    evaluated = evaluate_commercial_offers(offers_df) if not offers_df.empty else pd.DataFrame()
    split_df = quotes_df.copy()
    if not split_df.empty and "total_line_cost" not in split_df.columns:
        qty = pd.to_numeric(split_df.get("qty", 1), errors="coerce").fillna(1)
        rate = pd.to_numeric(split_df.get("unit_rate", split_df.get("rate", 0)), errors="coerce").fillna(0)
        split_df["total_line_cost"] = qty * rate
    split_summary = optimize_split_order(split_df, min_order_value=min_order_value) if not split_df.empty else {"estimated_savings": 0.0}
    kpis = build_executive_kpis(evaluated, split_summary)
    benchmarked_rows = []
    if not quotes_df.empty:
        l1_rate = float(pd.to_numeric(quotes_df.get("unit_rate", quotes_df.get("rate", 0)), errors="coerce").min() or 0)
        for _, r in quotes_df.iterrows():
            desc = str(r.get("description", ""))
            rate = float(r.get("unit_rate", r.get("rate", 0)) or 0)
            bm = db.benchmark_rate(desc, rate)
            benchmarked_rows.append({"item": desc, "supplier": str(r.get("supplier", "")), "quoted_rate": rate, "benchmark_rate": bm.get("avg_rate"), "l1_rate": l1_rate, "qty": float(r.get("qty", 1) or 1), "history_flag": bm.get("status")})
    playbook = generate_negotiation_playbook(benchmarked_rows)
    return {"currency": currency, "kpis": kpis, "matches": matches, "evaluated": evaluated, "split": split_summary, "benchmarks": pd.DataFrame(benchmarked_rows), "playbook": pd.DataFrame(playbook)}
