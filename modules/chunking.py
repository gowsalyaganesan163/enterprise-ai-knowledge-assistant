
import re


def chunk_text(text, chunk_size=250, overlap=50):
    # Split the document whenever a numbered policy heading begins
    sections = re.split(r"(?m)(?=^\d+\.\s+[A-Z])", text)

    chunks = []

    for section in sections:
        section = section.strip()

        if not section:
            continue

        words = section.split()

        # Keep short policy sections together
        if len(words) <= chunk_size:
            chunks.append(section)
            continue

        # Split unusually long sections into smaller overlapping chunks
        start = 0

        while start < len(words):
            end = start + chunk_size
            chunk = " ".join(words[start:end])

            if chunk.strip():
                chunks.append(chunk)

            start += chunk_size - overlap

    return chunks
