def calculate_scores(responses):
    score_map = {
        "Strong": 4,
        "Moderate": 2,
        "Weak": 0
    }
    
    sections = {
        "governance": [f"Governance & Decision-Making_{i}" for i in range(1, 6)],
        "financial": [f"Financial Discipline_{i}" for i in range(1, 6)],
        "time": [f"Time & Delivery Control_{i}" for i in range(1, 6)],
        "risk": [f"Risk & Uncertainty Management_{i}" for i in range(1, 6)],
        "sustainability": [f"Sustainability & Long-Term Value_{i}" for i in range(1, 6)]
    }
    
    weights = {
        "governance": 0.30,
        "financial": 0.25,
        "time": 0.15,
        "risk": 0.20,
        "sustainability": 0.10
    }
    
    section_scores = {}
    
    for section, keys in sections.items():
        total = sum(score_map[responses[key]] for key in keys)
        max_score = 5 * 4
        section_scores[section] = (total / max_score) * 100
    
    overall_score = sum(
        section_scores[section] * weights[section]
        for section in sections.keys()
    )
    
    return {
        "overall": overall_score,
        "governance": section_scores["governance"],
        "financial": section_scores["financial"],
        "time": section_scores["time"],
        "risk": section_scores["risk"],
        "sustainability": section_scores["sustainability"]
    }

def get_risk_level(score):
    if score >= 75:
        return "Low Risk"
    elif score >= 50:
        return "Medium Risk"
    elif score >= 25:
        return "High Risk"
    else:
        return "Critical Risk"