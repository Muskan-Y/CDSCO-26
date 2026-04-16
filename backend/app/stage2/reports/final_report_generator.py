def generate_inspection_report(notes):
    blocks = notes.split(".")
    return {
        "title": "CDSCO Site Inspection Report",
        "observations": blocks,
        "status": "Requires Action" if len(blocks) > 3 else "Compliant"
    }