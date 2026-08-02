import re                      # Regex module — used to pattern-match emails, phone numbers, etc.
from extract import extract_text_from_pdf, clean_text  # Reuse Phase 1 functions instead of rewriting them
import fitz


def extract_email(text):
    """
    Finds an email address using a regex pattern.
    """
    pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
    match = re.search(pattern, text)   # search() finds the FIRST match in the whole string
    return match.group() if match else None   # .group() returns the matched text; None if nothing found


def extract_phone(text):
    """
    Finds a phone number (handles common formats: +91-9876543210, 9876543210, etc.)
    """
    pattern = r'(\+?\d{1,3}[-.\s]?)?\d{10}'
    match = re.search(pattern, text)
    return match.group() if match else None


import re

def extract_name(pdf_path):
    """
    Extracts the name by finding the text with the LARGEST font size
    on the first page — since resumes almost always style the name
    as the biggest text on the page.
    """
    doc = fitz.open(pdf_path)
    first_page = doc[0]

    blocks = first_page.get_text("dict")["blocks"]   # get detailed text info, not just plain text

    max_font_size = 0
    name_candidate = ""

    for block in blocks:
        if "lines" not in block:
            continue                     # skip image blocks (no text lines)

        for line in block["lines"]:
            for span in line["spans"]:   # a 'span' is a run of text with consistent font/size
                text = span["text"].strip()
                size = span["size"]      # font size of this text run

                if not text:
                    continue

                if size > max_font_size:
                    max_font_size = size
                    name_candidate = text

    doc.close()
    return name_candidate


def extract_skills(text, skill_keywords):
    """
    Checks which known skills (from a predefined list) appear in the resume text.
    skill_keywords = a list YOU provide, e.g. ["Python", "SQL", "Machine Learning"]
    """
    text_lower = text.lower()                 # Lowercase everything for case-insensitive matching
    found_skills = []

    for skill in skill_keywords:
        if skill.lower() in text_lower:       # Check if skill appears anywhere in the text
            found_skills.append(skill)

    return found_skills


if __name__ == "__main__":
    raw_text = extract_text_from_pdf("resume.pdf")
    cleaned_text = clean_text(raw_text)

    # Step 2: define skills you want to detect (expand this list as needed)
    skill_list = [
        "Python", "Java", "C++", "SQL", "Machine Learning",
        "Deep Learning", "NumPy", "Pandas", "Scikit-learn",
        "TensorFlow", "PyTorch", "Git", "React", "Flask", "Django"
    ]

    # Step 3: extract structured fields
    name = extract_name("resume.pdf")
    email = extract_email(cleaned_text)
    phone = extract_phone(cleaned_text)
    skills = extract_skills(cleaned_text, skill_list)

    # Step 4: display results
    print("Name:", name)
    print("Email:", email)
    print("Phone:", phone)
    print("Skills found:", skills)