import pdfplumber
from werkzeug.datastructures import FileStorage

def extract_text(file: FileStorage) -> str:
    text = ""
    with pdfplumber.open(file.stream) as pdf:
        for page in pdf.pages:
            text += page.extract_text() or ""
    return text
