import spacy
nlp = spacy.load("en_core_web_sm")

# same SKILL_LIST as in app.py or import it
SKILLS = {"python","java","sql","flask","django",
          "tensorflow","pytorch","aws","excel"}

def preprocess_text(text: str) -> str:
    doc = nlp(text)
    return " ".join([t.lemma_.lower() for t in doc if t.is_alpha and not t.is_stop])

def extract_skills(text: str):
    low = text.lower()
    return [s for s in SKILLS if s in low]
