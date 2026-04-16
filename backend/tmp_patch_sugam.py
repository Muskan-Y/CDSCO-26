from pathlib import Path
path = Path('backend/app/summariser/sugam.py')
text = path.read_text(encoding='utf-8')
old = '    # minimal text‑based fallback\n    return {\n        "status": "Application detected",\n        "note": "Text‑based SUGAM parsing applied"\n    }\n'
new = '''    # minimal text‑based fallback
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
'''
if old not in text:
    old = old.replace('‑', '-')
if old not in text:
    raise RuntimeError('Old snippet not found')
path.write_text(text.replace(old, new), encoding='utf-8')
print('patched', path)
