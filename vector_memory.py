import os
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer
from config import VECTOR_STORE_PATH, TOP_K_MEMORY

class VectorMemory:
    def __init__(self):
        os.makedirs(VECTOR_STORE_PATH, exist_ok=True)

        self.index_file = os.path.join(VECTOR_STORE_PATH, "memory.index")
        self.text_file = os.path.join(VECTOR_STORE_PATH, "memory.txt")

        # Load embedding model locally
        self.model = SentenceTransformer("all-MiniLM-L6-v2")
        self.embedding_dim = self.model.get_sentence_embedding_dimension()

        if os.path.exists(self.index_file):
            self.index = faiss.read_index(self.index_file)
            with open(self.text_file, "r", encoding="utf-8") as f:
                self.texts = f.read().splitlines()
        else:
            self.index = faiss.IndexFlatL2(self.embedding_dim)
            self.texts = []

    def _embed(self, text: str) -> np.ndarray:
        embedding = self.model.encode(text)
        return np.array(embedding).astype("float32")

    def add(self, text: str):
        embedding = self._embed(text)
        self.index.add(np.array([embedding]))
        self.texts.append(text)

        faiss.write_index(self.index, self.index_file)
        with open(self.text_file, "w", encoding="utf-8") as f:
            f.write("\n".join(self.texts))

    def search(self, query: str):
        if len(self.texts) == 0:
            return []

        query_vec = self._embed(query)
        distances, indices = self.index.search(
            np.array([query_vec]), TOP_K_MEMORY
        )

        return [self.texts[i] for i in indices[0] if i < len(self.texts)]
