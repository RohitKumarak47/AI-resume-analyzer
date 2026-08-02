import fitz

def extract_text_from_pdf(pdf_path):
    doc = fitz.open(pdf_path)
    full_text = ""
    for page_num in range(len(doc)):
        page = doc[page_num]
        text = page.get_text()
        full_text += text
    doc.close()
    return full_text


def clean_text(raw_text):
    lines = raw_text.split("\n")
    lines = [line.strip() for line in lines]
    lines = [line for line in lines if line]
    cleaned = "\n".join(lines)
    return cleaned


if __name__ == "__main__":
    pdf_path = "resume.pdf"
    raw_text = extract_text_from_pdf(pdf_path)
    cleaned_text = clean_text(raw_text)
    print(cleaned_text)

    with open("extracted_resume.txt", "w", encoding="utf-8") as f:
        f.write(cleaned_text)