from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import os


def get_job_description_interactive():
    """
    Lets the user paste a job description directly into the terminal.
    User presses Enter twice (submits a blank line) to signal they're done pasting.
    """
    print("Paste the Job Description below.")
    print("Press ENTER on an empty line when you're done:\n")

    lines = []
    while True:
        line = input()              # reads one line of input at a time
        if line.strip() == "":      # empty line = user pressed Enter with nothing typed = done
            break
        lines.append(line)

    jd_text = "\n".join(lines)      # join all collected lines back into one full text block
    return jd_text


def get_job_description_from_file(file_path):
    """
    Reads JD from a .txt file — kept for flexibility if you want to test with a fixed file instead.
    """
    with open(file_path, "r", encoding="utf-8") as f:
        return f.read()


def calculate_match_score(resume_text, jd_text):
    documents = [resume_text, jd_text]
    vectorizer = TfidfVectorizer(stop_words="english")
    tfidf_matrix = vectorizer.fit_transform(documents)
    similarity_score = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])[0][0]
    percentage_score = round(similarity_score * 100, 2)
    return percentage_score


def find_missing_skills(resume_text, jd_text, skill_keywords):
    resume_lower = resume_text.lower()
    jd_lower = jd_text.lower()
    jd_skills = [skill for skill in skill_keywords if skill.lower() in jd_lower]
    missing_skills = [skill for skill in jd_skills if skill.lower() not in resume_lower]
    return missing_skills


if __name__ == "__main__":
    from extract import extract_text_from_pdf, clean_text

    # Step 1: get resume text (Phase 1)
    raw_resume = extract_text_from_pdf("resume.pdf")
    resume_text = clean_text(raw_resume)

    # Step 2: get JD interactively from user input
    jd_text = get_job_description_interactive()

    # Step 3: calculate match score
    score = calculate_match_score(resume_text, jd_text)

    # Step 4: check missing skills
    skill_list = [
        "Python", "Java", "C++", "SQL", "Machine Learning",
        "Deep Learning", "NumPy", "Pandas", "Scikit-learn",
        "TensorFlow", "PyTorch", "Git", "React", "Flask", "Django"
    ]
    missing = find_missing_skills(resume_text, jd_text, skill_list)

    # Step 5: display report
    print("\n--- ANALYSIS REPORT ---")
    print(f"Match Score: {score}%")
    print("Missing Skills (present in JD, not in resume):", missing if missing else "None — great match!")