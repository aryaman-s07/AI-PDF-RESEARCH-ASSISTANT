
import faiss
import numpy as np


def create_index(embeddings):
    dimension = embeddings.shape[1]

    index = faiss.IndexFlatL2(dimension)

    index.add(
        np.array(embeddings).astype("float32")
    )

    return index


def search_index(index, query_embedding, chunks, k=3, distance_threshold=None):

    distances, indices = index.search(
        np.array(query_embedding).astype("float32"),
        k
    )

    results = []

    for distance, i in zip(distances[0], indices[0]):

        if i == -1:
            continue

        # Skip chunks that are too far from the query
        if distance_threshold is not None and distance > distance_threshold:
            continue

        chunk = chunks[i]

        results.append({
            "chunk_id": chunk["chunk_id"],
            "page": chunk["page"],
            "text": chunk["text"],
            "distance": float(distance)
        })

    return results



def save_index(index, path="faiss_index.bin"):
    faiss.write_index(index, path)


def load_index(path="faiss_index.bin"):
    return faiss.read_index(path)
