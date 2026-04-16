import spacy

nlp = spacy.load("en_core_web_sm")

SENSITIVE_ENTITIES = {"PERSON", "ORG", "GPE"}

def detect_entities(text: str):
    doc = nlp(text)
    return [(ent.text, ent.label_) for ent in doc.ents
            if ent.label_ in SENSITIVE_ENTITIES]