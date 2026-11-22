
from pathlib import Path


SUPPORTED_EXTENSIONS = {".pdf", ".docx", ".txt"}


def validate_document(file_path):
    """Check whether the uploaded file has a supported extension."""
    extension = Path(file_path).suffix.lower()

    if extension not in SUPPORTED_EXTENSIONS:
        raise ValueError(f"Unsupported file type: {extension}")

    return True


def get_document_name(file_path):
    """Return the filename of a document."""
    return Path(file_path).name
