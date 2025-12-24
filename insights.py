def generate_insight(scores, risk_level):
    weakest_axis = min(
        [
            ("governance", scores["governance"]),
            ("financial", scores["financial"]),
            ("time", scores["time"]),
            ("risk", scores["risk"]),
            ("sustainability", scores["sustainability"])
        ],
        key=lambda x: x[1]
    )
    
    axis_name = weakest_axis[0]
    axis_score = weakest_axis[1]
    
    insights = {
        "governance": {
            "Critical Risk": "This project operates without functional governance. Decision-making authority is diffuse or non-existent. Strategic reversals are routine. The project is controlled by forces other than management intent. No board should tolerate this structural void. Immediate executive reset required.",
            "High Risk": "Governance structures exist on paper but lack enforcement. Decisions are made without accountability or durability. The project drifts between conflicting priorities with no anchor. This is not a project—it is a negotiation with no outcome. Leadership intervention is overdue.",
            "Medium Risk": "Governance is inconsistent. Decision rights are unclear or contested. Strategic intent is undermined by process dysfunction. The project can be salvaged, but only if a single authority is empowered and protected from interference. Current trajectory leads to mediocrity.",
            "Low Risk": "Governance is functional but not optimized. Decision-making is adequate but could be sharper. The project will likely deliver, but value is being eroded by avoidable friction. Tighten accountability and reduce decision latency."
        },
        "financial": {
            "Critical Risk": "Financial discipline has collapsed. The budget is a fiction. Cost overruns are not analyzed—they are accepted. Contingency is reactive theater. This project is destroying capital without measurement or accountability. Halt funding until controls are established.",
            "High Risk": "Financial management is weak and reactive. Cost overruns are frequent and poorly understood. Value engineering is absent. The project is spending without optimizing. Every dollar beyond plan is a governance failure. Immediate corrective action required.",
            "Medium Risk": "Financial controls are present but not rigorous. Cost discipline is episodic. The project will overspend, but may still deliver acceptable value if leadership sharpens financial accountability and institutes systematic value engineering.",
            "Low Risk": "Financial management is sound. Budget linkage to outcomes is clear. Cost discipline is practiced. Some optimization opportunities remain, but the project is not hemorrhaging value through financial mismanagement."
        },
        "time": {
            "Critical Risk": "Time management has failed. The schedule is aspirational fiction. Delays are structural and unaddressed. Decision latency is crippling velocity. This project is not late—it is adrift. Time is being consumed without producing value. Executive intervention required immediately.",
            "High Risk": "Time control is weak. Delays are chronic and poorly managed. The schedule is not grounded in reality. Contractors face no meaningful accountability. The project will deliver late and over budget. Leadership must impose time discipline now.",
            "Medium Risk": "Time management is inconsistent. The schedule exists but lacks rigor. Delays are addressed reactively. The project can recover if time is treated as a strategic asset and decision latency is eliminated.",
            "Low Risk": "Time management is functional. The schedule is realistic and tracked. Delays are addressed with structure. Some efficiency gains are possible, but the project is not suffering from time mismanagement."
        },
        "risk": {
            "Critical Risk": "Risk management is non-existent. Risks are neither identified nor tracked. The project is operating blind. Early warning systems are absent. This is not risk management—it is willful ignorance. The project will encounter predictable crises without mitigation. Unacceptable.",
            "High Risk": "Risk management is superficial. Risks are listed but not quantified or actively managed. Mitigation responsibilities are unclear. The project is vulnerable to foreseeable shocks. Leadership must establish real risk discipline immediately.",
            "Medium Risk": "Risk management exists but lacks depth. Risks are tracked but not rigorously quantified. Mitigation is incomplete. The project can be protected if risk management is elevated from compliance exercise to strategic tool.",
            "Low Risk": "Risk management is functional. Risks are identified, quantified, and monitored. Mitigation plans exist and have clear ownership. Some refinement possible, but the project is not exposed to unmanaged risk."
        },
        "sustainability": {
            "Critical Risk": "Sustainability is not considered. Long-term operating costs are ignored. The project creates no durable value. If stopped today, it would be a total loss. This is not a project—it is waste. Board-level review required.",
            "High Risk": "Sustainability is an afterthought. Long-term value is not embedded in decisions. Operating costs will erode any delivery value. The project may complete but will not endure. Leadership must redefine success beyond delivery.",
            "Medium Risk": "Sustainability is acknowledged but not prioritized. Long-term value is inconsistently considered. The project will deliver but may not age well. Strategic intent must extend beyond ribbon-cutting.",
            "Low Risk": "Sustainability is embedded in decision-making. Long-term operating costs are considered. The project is designed to create durable value. Some optimization possible, but strategic intent is sound."
        }
    }
    
    return insights[axis_name][risk_level]
```

---

## File: requirements.txt
```
streamlit==1.31.0
pandas==2.1.4