import json
import spacy
from pathlib import Path

nlp = spacy.load("en_core_web_sm")

# Load enhanced intents
intent_path = Path(__file__).parent / "intent_data.json"
with open(intent_path, "r") as f:
    INTENT_KEYWORDS = json.load(f)

def analyze(tokens):
    text = " ".join(tokens).lower()
    doc = nlp(text)
    keywords = [token.lemma_ for token in doc if token.pos_ in ["NOUN","VERB","ADJ"]]

    for intent, phrases in INTENT_KEYWORDS.items():
        for phrase in phrases:
            phrase_words = phrase.split()
            if any(word in text for word in phrase_words):
                return intent
            if any(word in keywords for word in phrase_words):
                return intent
    return "unknown"
