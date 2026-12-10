"""
resume_parser.py
-----------------
Extracts raw text from an uploaded PDF resume and applies lightweight NLP
(keyword matching + regex + heuristics) to pull out structured fields:
name, email, phone, education, skills, projects, certifications, experience.

This is intentionally rule/keyword based (no heavy ML model download needed)
so the project runs fully offline, while still being genuine NLP text
processing (tokenization, keyword matching, section detection) rather than
a stub.
"""
import re
import pdfplumber

# A reasonably broad skill vocabulary used for keyword matching against resume text.
SKILL_KEYWORDS = [
    "python", "java", "javascript", "typescript", "c++", "c#", "c",
    "react", "react.js", "angular", "vue", "node.js", "node", "express",
    "flask", "django", "fastapi", "spring", "spring boot",
    "html", "html5", "css", "css3", "bootstrap", "tailwind", "sass",
    "mongodb", "mysql", "postgresql", "sqlite", "oracle", "redis", "firebase",
    "aws", "azure", "gcp", "docker", "kubernetes", "jenkins", "git", "github",
    "linux", "bash", "shell scripting",
    "machine learning", "deep learning", "nlp", "computer vision",
    "scikit-learn", "tensorflow", "pytorch", "keras", "pandas", "numpy",
    "data analysis", "data science", "power bi", "tableau", "excel",
    "rest api", "graphql", "microservices", "api development",
    "android", "ios", "flutter", "react native", "kotlin", "swift",
    "php", "laravel", "ruby", "ruby on rails", "go", "golang", "rust",
    "agile", "scrum", "jira", "ci/cd", "testing", "unit testing",
    "system design", "data structures", "algorithms", "oop",
]

EDUCATION_KEYWORDS = [
    "b.tech", "btech", "bachelor", "b.e", "be", "bca", "b.sc", "bsc",
    "m.tech", "mtech", "master", "m.e", "me", "mca", "m.sc", "msc",
    "mba", "phd", "diploma", "high school", "hsc", "ssc", "cbse", "icse",
]

EMAIL_REGEX = re.compile(r"[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+")
PHONE_REGEX = re.compile(r"(?:\+?\d{1,3}[-.\s]?)?\(?\d{3,5}\)?[-.\s]?\d{3,4}[-.\s]?\d{3,4}")


def extract_text_from_pdf(file_path: str) -> str:
    """Extract raw text from a PDF file using pdfplumber."""
    text_parts = []
    with pdfplumber.open(file_path) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text() or ""
            text_parts.append(page_text)
    return "\n".join(text_parts)


def clean_text(text: str) -> str:
    text = text.replace("\r", "\n")
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\n{2,}", "\n", text)
    return text.strip()


def extract_name(text: str) -> str:
    """Heuristic: the first non-empty line that isn't an email/phone is likely the name."""
    lines = [l.strip() for l in text.split("\n") if l.strip()]
    for line in lines[:5]:
        if EMAIL_REGEX.search(line) or PHONE_REGEX.search(line):
            continue
        if len(line.split()) <= 5 and not any(ch.isdigit() for ch in line):
            return line
    return ""


def extract_email(text: str) -> str:
    match = EMAIL_REGEX.search(text)
    return match.group(0) if match else ""


def extract_phone(text: str) -> str:
    for match in PHONE_REGEX.finditer(text):
        digits = re.sub(r"\D", "", match.group(0))
        if 10 <= len(digits) <= 13:
            return match.group(0).strip()
    return ""


def extract_skills(text: str) -> list:
    text_lower = text.lower()
    found = []
    for skill in SKILL_KEYWORDS:
        pattern = r"\b" + re.escape(skill) + r"\b"
        if re.search(pattern, text_lower):
            found.append(skill)
    # de-duplicate while preserving order
    seen = set()
    result = []
    for s in found:
        if s not in seen:
            seen.add(s)
            result.append(s)
    return result


def extract_section(text: str, section_names: list, next_section_names: list) -> str:
    """Grab the block of text between a section heading and the next heading."""
    lower = text.lower()
    start_idx = -1
    for name in section_names:
        idx = lower.find(name)
        if idx != -1:
            start_idx = idx
            break
    if start_idx == -1:
        return ""

    end_idx = len(text)
    for name in next_section_names:
        idx = lower.find(name, start_idx + 1)
        if idx != -1 and idx < end_idx:
            end_idx = idx

    return text[start_idx:end_idx].strip()


def extract_education(text: str) -> str:
    section = extract_section(
        text,
        ["education", "academic background", "qualification"],
        ["experience", "projects", "skills", "certifications", "achievements"],
    )
    if section:
        return section
    # fallback: list matched education keywords found anywhere
    lower = text.lower()
    matched = [kw for kw in EDUCATION_KEYWORDS if kw in lower]
    return ", ".join(sorted(set(matched)))


def extract_projects(text: str) -> str:
    return extract_section(
        text,
        ["projects", "academic projects", "personal projects"],
        ["certifications", "experience", "skills", "achievements", "education"],
    )


def extract_certifications(text: str) -> str:
    return extract_section(
        text,
        ["certifications", "certificates", "licenses"],
        ["experience", "projects", "skills", "achievements", "education"],
    )


def extract_experience(text: str) -> str:
    return extract_section(
        text,
        ["experience", "work experience", "internship", "internships", "employment"],
        ["projects", "certifications", "skills", "achievements", "education"],
    )


def parse_resume(file_path: str) -> dict:
    """
    Full pipeline: PDF -> text -> clean -> extract structured fields.
    Returns a dict suitable for storing in the `resumes` collection.
    """
    raw_text = extract_text_from_pdf(file_path)
    text = clean_text(raw_text)

    return {
        "raw_text": raw_text,
        "cleaned_text": text,
        "name": extract_name(text),
        "email": extract_email(text),
        "phone": extract_phone(text),
        "skills": extract_skills(text),
        "education": extract_education(text),
        "projects": extract_projects(text),
        "certifications": extract_certifications(text),
        "experience": extract_experience(text),
    }
