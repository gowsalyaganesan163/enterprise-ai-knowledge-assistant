
from sentence_transformers import CrossEncoder


_reranker = None


def get_reranker():
    global _reranker

    if _reranker is None:
        _reranker = CrossEncoder(
            "cross-encoder/ms-marco-MiniLM-L-6-v2"
        )

    return _reranker


def rerank_documents(query, documents, top_k=3):
    if not documents:
        return []

    model = get_reranker()

    pairs = [
        (query, document["text"])
        for document in documents
    ]

    scores = model.predict(pairs)

    ranked_documents = []

    for document, score in zip(documents, scores):
        result = document.copy()
        result["rerank_score"] = float(score)

        ranked_documents.append(result)

    ranked_documents.sort(
        key=lambda item: item["rerank_score"],
        reverse=True
    )

    return ranked_documents[:top_k]
