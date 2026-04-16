def prioritise(severity, is_duplicate=False):
    if is_duplicate:
        return "No Action"
    if severity == "Fatal":
        return "High Priority"
    if severity == "Serious":
        return "Medium Priority"
    return "Low Priority"