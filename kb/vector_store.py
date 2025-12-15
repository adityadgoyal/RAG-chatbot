import faiss
import pickle
import os
import numpy as np

INDEX_PATH = "data/faiss.index"
META_PATH = "data/metadata.pkl"

def save_faiss_index(embeddings, texts, metadatas):
    dim = len(embeddings[0])
    index = faiss.IndexFlatL2(dim)
    index.add(np.array(embeddings).astype("float32"))

    os.makedirs("data", exist_ok=True)
    faiss.write_index(index, INDEX_PATH)

    with open(META_PATH, "wb") as f:
        pickle.dump({"texts": texts, "metadatas": metadatas}, f)

def load_faiss_index():
    index = faiss.read_index(INDEX_PATH)
    with open(META_PATH, "rb") as f:
        data = pickle.load(f)
    return index, data
