import re

PII_REGEX = {
    "AADHAAR": r"\b\d{4}-\d{4}-\d{4}\b",
    "PHONE": r"\b[6-9]\d{9}\b",
    "DATE": r"\b\d{2}-[A-Za-z]{3}-\d{4}\b"
}