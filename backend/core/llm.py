import requests
from app.config import OLLAMA_URL, OLLAMA_MODEL

def ask_llm(question, context):
    prompt = f"""
Answer ONLY from the given context.
If the answer is not present, say "Not available in documents".

Context:
{context}

Question:
{question}
"""

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": OLLAMA_MODEL,
            "messages": [{"role": "user", "content": prompt}],
            "stream": False
        }
    )

    return response.json()["message"]["content"]