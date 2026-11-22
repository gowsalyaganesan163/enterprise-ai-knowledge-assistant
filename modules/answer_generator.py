
import os
from openai import OpenAI


_client = None


def get_client():
    global _client

    if _client is None:
        _client = OpenAI(
            api_key=os.getenv("OPENAI_API_KEY")
        )

    return _client


def generate_answer(question, context_documents):
    if not context_documents:
        return "I could not find relevant information in the uploaded documents."

    context = "\n\n".join(
        document["text"]
        for document in context_documents
    )

    prompt = f"""
You are an enterprise knowledge assistant.

Answer the question using ONLY the provided context.
If the context does not contain the answer, say you don't
have enough information.
Do not invent facts.

CONTEXT:
{context}

QUESTION:
{question}

ANSWER:
"""

    client = get_client()

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {
                "role": "system",
                "content": "You answer questions using provided documents."
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0
    )

    return response.choices[0].message.content
