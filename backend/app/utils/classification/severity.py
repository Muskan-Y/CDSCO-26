def classify_severity(text: str):
    t = text.lower()

    if "death" in t:
        return "Death"
    if "disability" in t:
        return "Disability"
    if any(k in t for k in ["admitted", "hospital", "icu"]):
        return "Hospitalisation"
    return "Other"

def prioritise_case(severity: str):
    if severity in ["Death", "Disability"]:
        return "High"
    if severity == "Hospitalisation":
        return "Medium"
    return "Low"