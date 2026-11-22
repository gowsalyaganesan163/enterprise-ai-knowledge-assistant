
def precision_at_k(retrieved, relevant, k=5):
    retrieved_top_k = retrieved[:k]

    if not retrieved_top_k:
        return 0.0

    relevant_count = sum(
        1 for document in retrieved_top_k
        if document in relevant
    )

    return relevant_count / len(retrieved_top_k)


def recall_at_k(retrieved, relevant, k=5):
    retrieved_top_k = retrieved[:k]

    if not relevant:
        return 0.0

    relevant_count = sum(
        1 for document in retrieved_top_k
        if document in relevant
    )

    return relevant_count / len(relevant)


def reciprocal_rank(retrieved, relevant):
    for rank, document in enumerate(retrieved, start=1):
        if document in relevant:
            return 1 / rank

    return 0.0
