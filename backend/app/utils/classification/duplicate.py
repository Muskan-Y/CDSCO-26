import hashlib

def fingerprint(text: str):
    normalized = text.lower().strip()
    return hashlib.sha256(normalized.encode()).hexdigest()

def detect_duplicates(texts: list[str]):
    seen = {}
    duplicates = []

    for idx, text in enumerate(texts):
        fp = fingerprint(text)
        if fp in seen:
            duplicates.append((seen[fp], idx))
        else:
            seen[fp] = idx

    return {
        "duplicate_pairs": duplicates,
        "duplicate_count": len(duplicates)
    }