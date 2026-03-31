import faiss
import numpy as np
import pickle
from app.config import INDEX_PATH, CHUNKS_PATH

def create_and_save_index(embeddings, chunks):
    index = faiss.IndexFlatL2(embeddings.shape[1])
    index.add(np.array(embeddings))

    faiss.write_index(index, INDEX_PATH)

    with open(CHUNKS_PATH, "wb") as f:
        pickle.dump(chunks, f)


def load_index():
    index = faiss.read_index(INDEX_PATH)

    with open(CHUNKS_PATH, "rb") as f:
        chunks = pickle.load(f)

    return index, chunks


def search(query_vec, index, chunks, top_k=4):
    distances, indices = index.search(query_vec, top_k)
    return [chunks[i] for i in indices[0]]