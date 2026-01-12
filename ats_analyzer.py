import re

STOPWORDS = {
    "and","or","the","to","of","in","for","with","a","an","on","at","by","is","are"
}

def extract_keywords(text):
    words = re.findall(r"\b[a-zA-Z]{3,}\b", text.lower())
    return sorted(set(w for w in words if w not in STOPWORDS))

def analyze_resume(resume_text, jd_text):
    resume_keywords = extract_keywords(resume_text)
    jd_keywords = extract_keywords(jd_text)

    matched = set(resume_keywords) & set(jd_keywords)
    missing = set(jd_keywords) - set(resume_keywords)

    score = int((len(matched) / max(len(jd_keywords), 1)) * 100)

    return {
        "ats_score": score,
        "matched_keywords": sorted(matched),
        "missing_keywords": sorted(missing)
    }
