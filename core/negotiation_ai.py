def generate_negotiation_playbook(evaluated_rows: list[dict]) -> list[dict]:
    out = []
    for r in evaluated_rows:
        q_rate = float(r.get("quoted_rate",0)); l1_rate = float(r.get("l1_rate",q_rate)); bench = r.get("benchmark_rate")
        gap = round(((q_rate-l1_rate)/l1_rate)*100, 1) if l1_rate > 0 else 0.0
        lev = "HIGH" if gap>=12 else ("MEDIUM" if gap>=5 else "LOW")
        target = round(max(l1_rate, float(bench)*0.97) if bench else l1_rate*1.02, 3)
        saving = round(max(0.0, (q_rate-target)*float(r.get("qty",1))), 2)
        out.append({"item":r.get("item",""),"supplier":r.get("supplier",""),"leverage":lev,"target_rate":target,"estimated_saving":saving,"talking_point":f"Match L1/historical baseline ({target}) or request bundled freight/extended terms." if lev!="LOW" else "Rate competitive; negotiate warranty or delivery SLA."})
    return out
