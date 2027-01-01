import re

FREE_PROVIDERS = {"gmail.com", "yahoo.com", "hotmail.com", "outlook.com", "icloud.com", "aol.com"}
ROLE_PREFIXES = ("info", "sales", "admin", "office", "contact", "hello", "support")

def score_lead_quality(email: str, has_mx: bool = True, role_hint: str = "") -> dict:
    em = str(email or "").strip().lower()
    if "@" not in em:
        return {"score": 0, "tier": "INVALID", "reason": "malformed"}
    local, domain = em.split("@", 1)
    score = 40 if has_mx else 10
    reasons = ["mx_ok" if has_mx else "no_mx"]
    if domain not in FREE_PROVIDERS:
        score += 30
        reasons.append("corporate_domain")
    if not any(local.startswith(p) for p in ROLE_PREFIXES):
        score += 15
        reasons.append("direct_mailbox")
    if re.search(r"(procurement|tender|bid|estim|qs|commercial|purchas)", f"{local} {role_hint}".lower()):
        score += 15
        reasons.append("buyer_intent")
    score = min(score, 100)
    tier = "A_TIER" if score >= 80 else ("B_TIER" if score >= 55 else "C_TIER")
    return {"score": score, "tier": tier, "reasons": reasons}
