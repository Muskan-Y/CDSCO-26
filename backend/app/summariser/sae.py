def summarise_sae(text: str):
    t = text.lower()

    fatal_triggers = ["death", "expired", "died", "fatal", "succumbed", "deceased"]
    serious_triggers = [
        "admitted", "hospital", "hospitalised", "hospitalized", "icu",
        "intensive care", "serious", "anaphylaxis", "respiratory distress",
        "life-threatening", "life threatening", "ventilation", "intubated",
        "shock", "sepsis", "septic", "organ failure", "critical"
    ]

    # ✅ HIGHEST PRIORITY — FATAL OUTCOMES
    if any(word in t for word in fatal_triggers):
        severity = "Fatal"
        outcome = "Death"
        priority = "Immediate review"

    # ✅ SECOND PRIORITY — SERIOUS BUT NON‑FATAL
    elif any(word in t for word in serious_triggers):
        severity = "Serious"
        outcome = "Hospitalisation"
        priority = "Expedited review"

    # ✅ IF TEXT MENTIONS RECOVERY OR STABLE CONDITION
    elif any(marker in t for marker in ["recovered", "stable", "discharged", "resolved"]):
        severity = "Non-serious"
        outcome = "Recovered / Stable"
        priority = "Routine review"

    # ✅ OTHERWISE — NON‑SERIOUS DEFAULT
    else:
        severity = "Non-serious"
        outcome = "Recovered / Stable"
        priority = "Routine review"

    return {
        "event_summary": "Adverse event identified from clinical narrative.",
        "outcome": outcome,
        "severity": severity,
        "regulatory_priority": priority
    }