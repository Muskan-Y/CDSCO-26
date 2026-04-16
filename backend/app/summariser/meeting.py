def summarise_meeting(text: str):
    t = text.lower()

    MEETING_TERMS = [
        "meeting", "minutes", "agenda", "discussion",
        "decided", "committee", "action item", "resolution",
        "decision", "action", "task", "follow up", "next steps"
    ]

    if not any(term in t for term in MEETING_TERMS):
        return {
            "status": "No meeting context detected",
            "decisions": [],
            "action_items": [],
            "note": "Input text does not resemble meeting minutes or discussion transcript."
        }

    decisions = []
    action_items = []

    for line in [l.strip() for l in text.replace(";", ".").replace("\n", ".").split(".") if l.strip()]:
        lower_line = line.lower()
        if any(w in lower_line for w in ["approved", "rejected", "deferred", "decided", "decision"]):
            decisions.append(line)
        if any(w in lower_line for w in ["action", "task", "follow up", "follow-up", "due by", "owner"]):
            action_items.append(line)

    if not decisions and "decision" in t:
        decisions = [line for line in [l.strip() for l in text.split(".") if l.strip()] if "decision" in line.lower()]

    return {
        "decisions": decisions,
        "action_items": action_items
    }