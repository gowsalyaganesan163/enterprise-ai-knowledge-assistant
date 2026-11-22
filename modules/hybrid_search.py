
from rank_bm25 import BM25Okapi


class HybridSearch:
    def __init__(self, documents):
        self.documents = documents

        tokenized_documents = [
            document.lower().split()
            for document in documents
        ]

        self.bm25 = BM25Okapi(tokenized_documents)

    def keyword_search(self, query, top_k=5):
        query_tokens = query.lower().split()

        scores = self.bm25.get_scores(query_tokens)

        ranked_indices = sorted(
            range(len(scores)),
            key=lambda index: scores[index],
            reverse=True
        )[:top_k]

        results = []

        for index in ranked_indices:
            results.append({
                "text": self.documents[index],
                "score": float(scores[index])
            })

        return results
