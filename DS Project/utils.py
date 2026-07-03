import os
from docx import Document
from PyPDF2 import PdfReader


# ===============================
# Read TXT File
# ===============================
def read_txt(filepath):

    with open(filepath, "r", encoding="utf-8") as file:
        text = file.read()

    return text


# ===============================
# Read DOCX File
# ===============================
def read_docx(filepath):

    document = Document(filepath)

    text = ""

    for para in document.paragraphs:
        text += para.text + "\n"

    return text


# ===============================
# Read PDF File
# ===============================
def read_pdf(filepath):

    reader = PdfReader(filepath)

    text = ""

    for page in reader.pages:

        page_text = page.extract_text()

        if page_text:
            text += page_text + "\n"

    return text


# ===============================
# Detect File Type Automatically
# ===============================
def extract_text(filepath):

    extension = os.path.splitext(filepath)[1].lower()

    if extension == ".txt":
        return read_txt(filepath)

    elif extension == ".docx":
        return read_docx(filepath)

    elif extension == ".pdf":
        return read_pdf(filepath)

    else:
        return "Unsupported File Format"