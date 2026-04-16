def generate_inspection_report(notes: str):
    observations = [o.strip() for o in notes.split(".") if o.strip()]

    critical = [o for o in observations if "missing" in o.lower()
                or "non-compliant" in o.lower()]

    return {
        "report_type": "CDSCO Site Inspection Report",
        "summary": "Inspection observations consolidated.",
        "observations": observations,
        "critical_findings": critical,
        "overall_status": (
            "Requires corrective action"
            if critical else "Satisfactory"
        )
    }