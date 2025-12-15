import numpy as np
from sentence_transformers import SentenceTransformer
from kb.vector_store import load_faiss_index


class Retriever:
    def __init__(self):
        self.model = SentenceTransformer("all-MiniLM-L6-v2")
        self.index, self.data = load_faiss_index()

    def retrieve(self, query, top_k=5):
        query_embedding = self.model.encode([query]).astype("float32")
        distances, indices = self.index.search(query_embedding, top_k)

        results = []
        for idx in indices[0]:
            results.append({
                "text": self.data["texts"][idx],
                "source": self.data["metadatas"][idx]["source"]
            })
        return results
