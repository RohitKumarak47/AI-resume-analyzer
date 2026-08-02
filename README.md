# AI Resume Analyzer

A Python-based tool that extracts information from resumes (PDF) and compares them against job descriptions using NLP techniques to generate a match score and identify missing skills.

## Features
- Extracts text from PDF resumes using PyMuPDF
- Parses candidate name, email, phone number, and skills
- Compares resume against any pasted job description using TF-IDF + Cosine Similarity
- Identifies skills missing from the resume that the job description requires
- Works with any resume PDF and any job description — fully interactive

## Tech Stack
- Python
- PyMuPDF (fitz) — PDF text extraction
- scikit-learn — TF-IDF vectorization and cosine similarity
- Regex — email/phone parsing

## How It Works
1. Provide the path to a resume PDF
2. Paste any job description
3. The tool extracts resume text, parses structured fields, and computes a match score
4. Outputs a final report: candidate details, match %, and missing skills

## Installation
```bash
git clone https://github.com/RohitKumarak47/AI-resume-analyzer.git
cd AI-resume-analyzer
pip install -r requirements.txt
```

## Usage
```bash
python main.py
```
Follow the prompts to enter a resume path and paste a job description.

## Project Structure
## Known Limitations
- TF-IDF cosine similarity scores can be misleadingly low for very short job descriptions, since it measures overall text similarity rather than exact requirement fulfillment. A future improvement would be hybrid scoring combining skill-overlap with text similarity.
- Name extraction relies on font-size detection (assumes the candidate's name is the largest text on the resume's first page).

## Future Improvements
- Web interface using Streamlit/Flask
- NLP-based Named Entity Recognition (spaCy) for more robust name extraction
- Support for DOCX resumes