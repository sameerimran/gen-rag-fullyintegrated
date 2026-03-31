from services.embeddings import embed_query
from services.vectorstore import load_index, search
from core.llm import ask_llm

def generate_answer(question: str):
    index, chunks = load_index()

    query_vec = embed_query(question)

    relevant_chunks = search(query_vec, index, chunks)

    context = "\n".join(relevant_chunks)

    return ask_llm(question, context)