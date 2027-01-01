def evaluate_milestone_gate(deliverables_done: int, deliverables_total: int, qa_approved: bool) -> dict:
    total = max(1, int(deliverables_total))
    done = max(0, min(total, int(deliverables_done)))
    pct = round((done / total) * 100.0, 2)
    return {"done": done, "total": total, "completion_pct": pct, "approved": bool(qa_approved) and done == total}
