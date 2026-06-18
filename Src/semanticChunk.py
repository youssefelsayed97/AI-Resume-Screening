from Src.embedder import model
import numpy as np


def semantic_chunk(content, threshold=0.75):
    sentences = content.split("\n")
    embeddings = model.encode(sentences)

    chunks = []
    current_chunk = [sentences[0]]
    current_vec = embeddings[0]

    for i in range(1, len(sentences)):
        sim = np.dot(current_vec, embeddings[i]) / (                      #Cosine Similarity rule = cos(θ)=∣A∣∣B∣A⋅B​
            np.linalg.norm(current_vec) * np.linalg.norm(embeddings[i])
        )

        if sim > threshold:
            current_chunk.append(sentences[i])
            current_vec = np.mean(
                [embeddings[j] for j in range(i+1-len(current_chunk), i+1)], #Full Mean Recalculation
                axis=0
            )
        else:
            chunks.append(" ".join(current_chunk))
            current_chunk = [sentences[i]]
            current_vec = embeddings[i]

    if current_chunk:
        chunks.append(" ".join(current_chunk))

    return chunks
