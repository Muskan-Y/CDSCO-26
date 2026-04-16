CHECKLISTS = {
    "clinical_trial": [
        "study protocol",
        "investigator brochure",
        "ethics committee approval",
        "informed consent document",
        "insurance / indemnity",
        "DSMB details",
        "case record form"
    ],
    "bioequivalence": [
        "protocol",
        "ethics committee approval",
        "bioanalytical method validation",
        "subject informed consent",
        "BA/BE site details"
    ]
}

APPLICATION_INDICATORS = [
    "application", "submitted", "ct-04", "ct-05",
    "protocol", "ethics committee", "investigator brochure",
    "sponsor"
]

def detect_application_type(text: str):
    t = text.lower()
    if "bioequivalence" in t or "ba/be" in t:
        return "bioequivalence"
    return "clinical_trial"

def summarise_sugam(input_data):
    """
    Handles BOTH:
    - free text (string)
    - structured CSV row (dict)
    """

    # ✅ CASE 1: CSV / structured input
    if isinstance(input_data, dict):
        required_fields = [
            "study_protocol",
            "ethics_committee_approval",
            "informed_consent",
            "insurance",
            "dsmb",
            "case_record_form"
        ]

        present = []
        missing = []

        for field in required_fields:
            value = input_data.get(field, "")
            if str(value).strip().lower() in ["yes", "present", "true"]:
                present.append(field)
            else:
                missing.append(field)

        return {
            "application_type": input_data.get("application_type", "Clinical Trial"),
            "present_items": present,
            "missing_items": missing,
            "completion_percentage": int(
                len(present) / len(required_fields) * 100
            )
        }

    # ✅ CASE 2: Free‑text input
    text = input_data.lower()

    indicators = [
        "application",
        "clinical trial",
        "protocol",
        "ethics committee",
        "ct-04",
        "ct-05"
    ]

    if not any(ind in text for ind in indicators):
        return {
            "status": "Not applicable",
            "reason": "Input does not appear to be a SUGAM regulatory application.",
            "recommendation": "Use Anonymisation or SAE workflow instead."
        }

    # minimal text‑based fallback
    checklist_keywords = {
        "study_protocol": ["study protocol", "protocol", "clinical protocol"],
        "ethics_committee_approval": ["ethics committee", "ethics committee approval", "ec approval"],
        "informed_consent": ["informed consent", "consent form", "subject consent"],
        "insurance": ["insurance", "indemnity", "insurance / indemnity", "insurance indemnity"],
        "dsmb": ["dsmb", "data safety monitoring board", "data safety monitoring"],
        "case_record_form": ["case record form", "crf", "case record"]
    }

    present = []
    missing = []

    for field, keywords in checklist_keywords.items():
        if any(keyword in text for keyword in keywords):
            present.append(field)
        else:
            missing.append(field)

    completion_percentage = int((len(present) / len(checklist_keywords)) * 100)
    status = "Complete" if completion_percentage >= 100 else "Incomplete"
    return {
        "status": status,
        "note": "Text‑based SUGAM parsing applied",
        "completion_percentage": completion_percentage,
        "present_items": present,
        "missing_items": missing,
        "application_type": "Clinical Trial"
    }