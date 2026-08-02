import os
from extract import extract_text_from_pdf, clean_text
from parser import extract_name, extract_email, extract_phone, extract_skills
from analyzer import get_job_description_interactive, calculate_match_score, find_missing_skills


def get_resume_path():
    """
    Asks the user for the resume PDF path/filename.
    Keeps asking until a valid, existing .pdf file is given.
    """
    while True:
        path = input("Enter the resume PDF filename (or full path): ").strip()

        if not os.path.isfile(path):
            print(f"File not found: '{path}'. Make sure the file exists and try again.\n")
            continue

        if not path.lower().endswith(".pdf"):
            print("Please provide a .pdf file.\n")
            continue

        return path   # valid file, exit the loop


def run_resume_analyzer(pdf_path):
    print("=" * 50)
    print("       AI RESUME ANALYZER")
    print("=" * 50)

    print("\n[1/3] Extracting text from resume...")
    raw_text = extract_text_from_pdf(pdf_path)
    cleaned_text = clean_text(raw_text)
    print("Done.")

    print("\n[2/3] Parsing candidate details...")
    skill_list = [
        "Python", "Java", "C++", "SQL", "Machine Learning",
        "Deep Learning", "NumPy", "Pandas", "Scikit-learn",
        "TensorFlow", "PyTorch", "Git", "React", "Flask", "Django"
    ]

    name = extract_name(pdf_path)
    email = extract_email(cleaned_text)
    phone = extract_phone(cleaned_text)
    skills = extract_skills(cleaned_text, skill_list)
    print("Done.")

    print("\n[3/3] Comparing against job description...")
    jd_text = get_job_description_interactive()
    score = calculate_match_score(cleaned_text, jd_text)
    missing = find_missing_skills(cleaned_text, jd_text, skill_list)
    print("Done.")

    print("\n" + "=" * 50)
    print("           FINAL REPORT")
    print("=" * 50)
    print(f"Name           : {name}")
    print(f"Email          : {email}")
    print(f"Phone          : {phone}")
    print(f"Skills Found   : {skills}")
    print(f"JD Match Score : {score}%")
    print(f"Missing Skills : {missing if missing else 'None — great match!'}")
    print("=" * 50)


if __name__ == "__main__":
    resume_path = get_resume_path()      # ask which resume to analyze — no more hardcoding
    run_resume_analyzer(resume_path)