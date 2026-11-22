
from modules.vector_store import VectorStore
from modules.hybrid_search import HybridSearch

vector_store = None
hybrid_search = None
all_chunks = []


def add_documents(chunks, embeddings):
    global vector_store, hybrid_search, all_chunks

    if not chunks:
        return

    if vector_store is None:
        vector_store = VectorStore(embeddings.shape[1])

    vector_store.add_embeddings(embeddings, chunks)

    all_chunks.extend(chunks)
    print("CHUNKS ADDED:", len(all_chunks))
    print("RETRIEVAL STORE ID:", id(all_chunks))


    hybrid_search = HybridSearch(all_chunks)


def search_semantic(query_embedding, top_k=5):
    if vector_store is None:
        return []

    return vector_store.search(query_embedding, top_k)


def search_keyword(query, top_k=5):
    if hybrid_search is None:
        return []

    return hybrid_search.keyword_search(query, top_k)


def has_documents():
    
    print("CHECKING DOCUMENTS:", len(all_chunks))
    print("RETRIEVAL STORE ID:", id(all_chunks))
    
    return len(all_chunks) > 0

print("RETRIEVAL STORE LOADED:", __name__)