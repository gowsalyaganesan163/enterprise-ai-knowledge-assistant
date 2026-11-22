
from flask import Blueprint, request, jsonify
from openai import OpenAIError

from modules.embeddings import generate_embeddings
from modules.retrieval_store import (
    search_semantic,
    search_keyword,
    has_documents
)
from modules.reranker import rerank_documents
from modules.answer_generator import generate_answer

chat_bp = Blueprint("chat", __name__)


@chat_bp.route("/chat", methods=["POST"])
def chat():

    data = request.get_json(silent=True) or {}
    question = data.get("question", "").strip()

    if not question:
        return jsonify({"error": "Question is required"}), 400

    if not has_documents():
        return jsonify({
            "question": question,
            "answer": "Please upload a document before asking questions.",
            "sources": []
        }), 200

    # 1. Generate query embedding
    query_embedding = generate_embeddings([question])

    # 2. Semantic retrieval
    semantic_results = search_semantic(query_embedding, top_k=5)

    # 3. Keyword retrieval
    keyword_results = search_keyword(question, top_k=5)

    # 4. Combine and deduplicate results
    combined = {}

    for result in semantic_results + keyword_results:
        text = result["text"]

        if text not in combined:
            combined[text] = {
                "text": text,
                "score": 0.0
            }

        combined[text]["score"] += result.get("score", 0.0)

    candidates = list(combined.values())

    # 5. Rerank candidates
    ranked_documents = rerank_documents(
        question,
        candidates,
        top_k=3
    )

    # Debug: print retrieved documents
    print("\n--- RETRIEVED DOCUMENTS ---")

    for i, document in enumerate(ranked_documents, start=1):
        print(f"\nDocument {i}:")
        print(document["text"])

    print("--------------------------\n")

    # 6. Generate answer with fallback
    try:
        answer = generate_answer(question, ranked_documents)

    except OpenAIError as error:
        print("OPENAI API ERROR:", str(error))

        if ranked_documents:
            answer = (
                "AI-generated response is temporarily unavailable. "
                "Here is the information retrieved from your documents:\n\n"
                + ranked_documents[0]["text"]
            )
        else:
            answer = "No relevant information was found in your documents."

    # 7. Extract source filenames
    sources = []

    for document in ranked_documents:
        text = document["text"]

        for line in text.splitlines():
            if line.startswith("Source: "):
                source_name = line.replace("Source: ", "", 1).strip()

                if source_name not in sources:
                    sources.append(source_name)

    # 8. Return response to frontend
    return jsonify({
        "question": question,
        "answer": answer,
        "sources": sources
    }), 200
