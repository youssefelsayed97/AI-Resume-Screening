from sentence_transformers import SentenceTransformer
import numpy as np

model = SentenceTransformer("all-MiniLM-L6-v2")


def get_embeddings(content):
    vectors = model.encode(content)
    return np.array(vectors).astype("float32")
