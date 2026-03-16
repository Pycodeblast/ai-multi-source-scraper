from datetime import datetime


def calculate_trust_score(author, url, date):

    # Author credibility
    author_score = 0.8 if author else 0.4

    # Domain authority
    if "pubmed" in url or "edu" in url:
        domain_score = 0.9
    elif "youtube" in url:
        domain_score = 0.7
    else:
        domain_score = 0.6

    # Recency
    recency_score = 0.7 if date else 0.4

    # Citation (simplified)
    citation_score = 0.6

    # Medical disclaimer
    disclaimer_score = 0.5

    trust = (
        0.25 * author_score +
        0.20 * citation_score +
        0.20 * domain_score +
        0.20 * recency_score +
        0.15 * disclaimer_score
    )

    return round(trust, 2)