DOCUMENT_TEMPLATES = {
    "clinical_application": [
        "study protocol",
        "investigator brochure",
        "ethics committee approval",
        "informed consent document",
        "insurance",
        "case record form"
    ],
    "sae_report": [
        "patient",
        "event",
        "date",
        "outcome",
        "hospital",
        "causality"
    ]
}

def detect_doc_type(text: str):
    t = text.lower()
    if "adverse event" in t or "sae" in t:
        return "sae_report"
    if "protocol" in t or "ethics committee" in t:
        return "clinical_application"
    return None

def check_completeness(text: str):
    doc_type = detect_doc_type(text)

    if not doc_type:
        return {
            "status": "Not applicable",
            "reason": "Text does not match a regulatory submission type"
        }

    required = DOCUMENT_TEMPLATES[doc_type]
    present = [f for f in required if f in text.lower()]
    missing = [f for f in required if f not in text.lower()]

    return {
        "document_type": doc_type,
        "present_fields": present,
        "missing_fields": missing,
        "completeness_percentage": int(len(present) / len(required) * 100)
    }