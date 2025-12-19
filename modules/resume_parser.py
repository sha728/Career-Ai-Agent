import spacy
import re
from pathlib import Path
from PyPDF2 import PdfReader
from modules.embeddings import normalize_skills

# -------------------------
# PROJECT PATHS (SAFE)
# -------------------------
ROOT_DIR = Path(__file__).resolve().parent.parent
SKILL_FILE = ROOT_DIR / "data" / "skill_ontology.txt"

# -------------------------
# LOAD SPACY MODEL SAFELY
# -------------------------
try:
    nlp = spacy.load("en_core_web_sm")
except OSError:
    raise RuntimeError(
        "spaCy model not found. Run:\n"
        "python -m spacy download en_core_web_sm"
    )

# -------------------------
# PDF TEXT EXTRACTION
# -------------------------
def extract_text_from_pdf(pdf_path: str) -> str:
    reader = PdfReader(pdf_path)
    text = ""

    for page in reader.pages:
        page_text = page.extract_text()
        if page_text:
            text += page_text + "\n"

    if not text.strip():
        raise ValueError("Empty or unreadable PDF.")

    return text.strip()


# -------------------------
# OPEN SKILL EXTRACTION
# -------------------------
def extract_skills(text: str):
    doc = nlp(text.lower())

    skill_phrases = set()
    current_phrase = []

    for token in doc:
        if (
            token.pos_ in {"NOUN", "PROPN", "ADJ"}
            and not token.is_stop
            and not token.like_email
            and not token.like_url
            and len(token.text) > 2
        ):
            current_phrase.append(token.text)
        else:
            if current_phrase:
                skill_phrases.add(" ".join(current_phrase))
                current_phrase = []

    if current_phrase:
        skill_phrases.add(" ".join(current_phrase))

    # Technical signal filter
    tech_signals = {
        "python", "sql", "machine", "learning", "model",
        "data", "analysis", "nlp", "ai", "ml",
        "deep", "cloud", "docker", "ci", "cd",
        "api", "system", "framework", "library"
    }

    skills = [
        phrase for phrase in skill_phrases
        if any(sig in phrase for sig in tech_signals)
        and len(phrase.split()) <= 4
    ]

    return list(set(skills))


# -------------------------
# EDUCATION EXTRACTION
# -------------------------
def extract_education(text: str):
    text_lower = text.lower()
    education_patterns = [
        "computer science",
        "engineering",
        "b.tech",
        "bachelor",
        "master",
        "m.tech",
        "phd",
        "university",
        "college"
    ]

    found = {e.upper() for e in education_patterns if e in text_lower}
    return list(found) if found else ["Not Found"]


# -------------------------
# EXPERIENCE KEYWORDS
# -------------------------
def extract_experience_keywords(text: str):
    doc = nlp(text.lower())
    keywords = []

    for token in doc:
        if (
            token.pos_ in {"NOUN", "PROPN"}
            and len(token.text) > 3
            and not token.is_stop
            and not token.like_email
            and not token.like_url
        ):
            keywords.append(token.text)

    return list(set(keywords[:20]))


# -------------------------
# GITHUB USERNAME EXTRACTION
# -------------------------
def extract_github_username(text):
    patterns = [
        r"https?://github\.com/([A-Za-z0-9_-]+)",
        r"www\.github\.com/([A-Za-z0-9_-]+)",
        r"github\.com/([A-Za-z0-9_-]+)"
    ]

    for pattern in patterns:
        match = re.search(pattern, text)
        if match:
            return match.group(1)

    return None



# -------------------------
# SKILL CONFIDENCE SCORING
# -------------------------
def compute_skill_confidence(normalized_skills, experience_keywords):
    confidence = {}

    for skill in normalized_skills:
        skill_lower = skill.lower()

        if any(skill_lower in kw for kw in experience_keywords):
            confidence[skill] = "High"
        else:
            confidence[skill] = "Medium"

    return confidence


# -------------------------
# MAIN PIPELINE
# -------------------------
def parse_resume(pdf_path: str):
    text = extract_text_from_pdf(pdf_path)

    raw_skills = extract_skills(text)

    # Load canonical skills safely
    with open(SKILL_FILE, encoding="utf-8") as f:
        canonical_skills = [line.strip() for line in f if line.strip()]

    normalized_skills = normalize_skills(raw_skills, canonical_skills)

    experience_keywords = extract_experience_keywords(text)
    skill_confidence = compute_skill_confidence(
        normalized_skills,
        experience_keywords
    )

    return {
        "raw_skills": raw_skills,
        "normalized_skills": normalized_skills,
        "skill_confidence": skill_confidence,
        "github_username": extract_github_username(text.lower()),
        "education": extract_education(text),
        "experience_keywords": experience_keywords
    }


# -------------------------
# SCRIPT ENTRY (DEBUG)
# -------------------------
if __name__ == "__main__":
    print(">>> resume_parser started")
    sample_path = ROOT_DIR / "data" / "resumes" / "sample_resume.pdf"
    result = parse_resume(str(sample_path))
    print(">>> RESULT:")
    print(result)
