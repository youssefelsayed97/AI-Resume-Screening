import faiss
from sentence_transformers import CrossEncoder
from pathlib import Path


class CVDatabase:
    def __init__(self, dim):
        self.index = faiss.IndexFlatIP(dim)
        self.data = []

    def add(self, vectors, metadata):
        faiss.normalize_L2(vectors)
        self.index.add(vectors)
        self.data.extend(metadata)

    def search(self, query_vector, k=5):
        faiss.normalize_L2(query_vector)
        scores, idx = self.index.search(query_vector, k)
        return scores, idx


crossEncoder = CrossEncoder("cross-encoder/ms-marco-MiniLM-L-6-v2")


def cross_encoder(job_description, all_chunks, indices, metadata):
    top_results= []
    pairs = [(job_description, all_chunks[i]) for i in indices[0]]

    scores = crossEncoder.predict(pairs)

    reranked = sorted(zip(scores, indices[0]), reverse=True)

    for score, idx in reranked:
        combination = Path(metadata[idx]).name, all_chunks[idx][:200]
        top_results.append(combination)

    return top_results