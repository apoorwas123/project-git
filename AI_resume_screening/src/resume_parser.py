import os
from PyPDF2 import PdfReader
from docx import Document


def extract_from_pdf(file_path):
    text = ""

    reader = PdfReader(file_path)

    for page in reader.pages:
        page_text = page.extract_text()

        if page_text:
            text += page_text + "\n"

    return text


def extract_from_docx(file_path):
    document = Document(file_path)

    text = ""

    for paragraph in document.paragraphs:
        text += paragraph.text + "\n"

    return text


def extract_resume_text(file_path):

    if not os.path.exists(file_path):
        return "File not found."

    extension = os.path.splitext(file_path)[1].lower()

    if extension == ".pdf":
        return extract_from_pdf(file_path)

    elif extension == ".docx":
        return extract_from_docx(file_path)

    else:
        return "Unsupported file format. Please use PDF or DOCX."


if __name__ == "__main__":

    file_path = input("Enter resume file path: ")

    resume_text = extract_resume_text(file_path)

    print("\n" + "=" * 60)
    print("EXTRACTED RESUME TEXT")
    print("=" * 60)

    print(resume_text)