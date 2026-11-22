
from pathlib import Path

import pytest

from modules.document_loader import validate_document
from modules.text_extractor import extract_text
from modules.chunking import chunk_text


def test_validate_txt_document(tmp_path):
    file_path = tmp_path / "sample.txt"
    file_path.write_text("sample content", encoding="utf-8")

    assert validate_document(file_path) is True


def test_reject_unsupported_file():
    with pytest.raises(ValueError):
        validate_document("sample.exe")


def test_extract_txt_file(tmp_path):
    file_path = tmp_path / "sample.txt"
    expected_text = "Enterprise knowledge assistant test."
    file_path.write_text(expected_text, encoding="utf-8")

    extracted_text = extract_text(file_path)

    assert extracted_text == expected_text


def test_chunking_pipeline(tmp_path):
    file_path = tmp_path / "sample.txt"

    file_path.write_text(
        "This is a test document with several words for chunking.",
        encoding="utf-8"
    )

    extracted_text = extract_text(file_path)

    chunks = chunk_text(
        extracted_text,
        chunk_size=5,
        overlap=1
    )

    assert len(chunks) >= 2
    assert all(isinstance(chunk, str) for chunk in chunks)
