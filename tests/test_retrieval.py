
from modules.chunking import chunk_text
from modules.evaluation import (
    precision_at_k,
    recall_at_k,
    reciprocal_rank
)


def test_chunk_text_returns_chunks():
    text = "one two three four five six seven eight nine ten"

    chunks = chunk_text(
        text,
        chunk_size=4,
        overlap=1
    )

    assert len(chunks) > 1
    assert all(chunk.strip() for chunk in chunks)


def test_chunk_overlap():
    text = "one two three four five six"

    chunks = chunk_text(
        text,
        chunk_size=3,
        overlap=1
    )

    assert chunks[0].split()[-1] == chunks[1].split()[0]


def test_precision_at_k():
    retrieved = ["A", "B", "C", "D"]
    relevant = ["A", "C"]

    score = precision_at_k(retrieved, relevant, k=4)

    assert score == 0.5


def test_recall_at_k():
    retrieved = ["A", "B", "C"]
    relevant = ["A", "C", "D"]

    score = recall_at_k(retrieved, relevant, k=3)

    assert abs(score - (2 / 3)) < 1e-6


def test_reciprocal_rank():
    retrieved = ["X", "B", "A"]
    relevant = ["A", "B"]

    score = reciprocal_rank(retrieved, relevant)

    assert score == 0.5


def test_reciprocal_rank_no_relevant_result():
    retrieved = ["X", "Y", "Z"]
    relevant = ["A"]

    score = reciprocal_rank(retrieved, relevant)

    assert score == 0.0
