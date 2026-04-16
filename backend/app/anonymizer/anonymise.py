import re
from app.anonymizer.pseudonymizer import pseudonymise
from app.anonymizer.nlp_detector import detect_entities
from app.anonymizer.rules import PII_REGEX

TOKEN_FIELDS = ["aadhaar", "phone"]
REDACT_FIELDS = ["patient_name", "diagnosis", "hospital"]

def anonymise_structured_row(row: dict) -> dict:
    anonymised = {}

    for key, value in row.items():
        v = str(value)

        if key in TOKEN_FIELDS:
            anonymised[key] = pseudonymise(v)

        elif key in REDACT_FIELDS:
            anonymised[key] = "[REDACTED]"

        else:
            anonymised[key] = v

    return anonymised


def anonymise_text(text: str) -> str:
    anonymised = text

    anonymised = re.sub(
        PII_REGEX["AADHAAR"],
        lambda m: pseudonymise(m.group(0)),
        anonymised
    )
    anonymised = re.sub(
        PII_REGEX["PHONE"],
        lambda m: pseudonymise(m.group(0)),
        anonymised
    )
    anonymised = re.sub(PII_REGEX["DATE"], "[REDACTED]", anonymised)

    for entity_text, entity_type in detect_entities(anonymised):
        anonymised = anonymised.replace(entity_text, "[REDACTED]")

    return anonymised