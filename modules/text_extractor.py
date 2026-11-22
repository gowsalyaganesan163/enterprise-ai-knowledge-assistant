
from pathlib import Path


def extract_text(file_path):
    """Extract text from PDF, DOCX, or TXT files."""
    extension = Path(file_path).suffix.lower()

    if extension == ".txt":
        return extract_txt(file_path)

    elif extension == ".pdf":
        return extract_pdf(file_path)

    elif extension == ".docx":
        return extract_docx(file_path)

    else:
        raise ValueError(f"Unsupported file type: {extension}")


def extract_txt(file_path):
    with open(file_path, "r", encoding="utf-8", errors="ignore") as file:
        return file.read()


def extract_pdf(file_path):
    import fitz  # PyMuPDF

    text = []

    with fitz.open(file_path) as document:
        for page in document:
            text.append(page.get_text())

    return "\n".join(text)


def extract_docx(file_path):
    from docx import Document

    document = Document(file_path)

    paragraphs = [
        paragraph.text
        for paragraph in document.paragraphs
        if paragraph.text.strip()
    ]

    return "\n".join(paragraphs)

