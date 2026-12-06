"""Rank household visits. Weights are placeholders."""


def score(h):
    s = 3 * h.get("overdue_vaccines", 0)
    days = h.get("days_to_due")
    if h.get("high_risk_pregnancy"):
        s += 10
    if days is not None and days <= 14:
        s += 5
    return s


def rank(households):
    return sorted(households, key=score, reverse=True)
