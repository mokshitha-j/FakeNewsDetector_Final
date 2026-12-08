def compute_credibility_score(domain_result=None, prediction=None, confidence=None, text=None):
    score = 50.0
    if domain_result:
        if "Verified" in domain_result: score += 30
        elif "Government" in domain_result: score += 35
        elif "Blog" in domain_result or "Unverified" in domain_result: score -= 15
    if prediction is not None and confidence is not None:
        if prediction == 1: score += 20 * confidence
        else: score -= 30 * (1 - confidence)
    if text:
        t = text.lower()
        if any(x in t for x in ["miracle","secret cure","shocking","you won't believe","breakthrough","scam"]):
            score -= 20
        if any(x in t for x in ["official","press release","announced","confirmed"]):
            score += 10
    score = max(0, min(100, score))
    return int(round(score))
