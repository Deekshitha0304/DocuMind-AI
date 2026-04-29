import faiss
import numpy as np
import pickle
import os

# L2 distance threshold for all-MiniLM-L6-v2 (384-dim space).
# FAISS IndexFlatL2 returns squared Euclidean distance — lower = more similar.
# Chunks with distance > this value are semantically too far and are dropped.
_SCORE_THRESHOLD = 1.5


def load_vectorstore(vectorstore_dir="vectorstore"):
    """
    Load the persisted FAISS index and chunk metadata from disk.

    Returns:
        (index, chunks): FAISS index object and list of chunk dicts.

    Raises:
        FileNotFoundError: If ingest.py has not been run yet.
    """
    index_path = os.path.join(vectorstore_dir, "faiss_index.bin")
    metadata_path = os.path.join(vectorstore_dir, "metadata.pkl")

    if not os.path.exists(index_path) or not os.path.exists(metadata_path):
        raise FileNotFoundError("Vector store not found. Please run ingest.py first.")

    index = faiss.read_index(index_path)
    with open(metadata_path, "rb") as f:
        chunks = pickle.load(f)

    return index, chunks


def retrieve(query_embedding, index, chunks, top_k=4, score_threshold=_SCORE_THRESHOLD):
    """
    Retrieve the top-k most similar chunks for a given query embedding,
    filtered by a maximum L2 distance threshold.

    Args:
        query_embedding:  1-D or 2-D numpy array of the encoded query.
        index:            FAISS index loaded from disk.
        chunks:           List of chunk dicts (text + metadata).
        top_k:            Maximum number of results to return.
        score_threshold:  Maximum L2 distance allowed (lower = stricter).

    Returns:
        List of matching chunk dicts. Empty list if nothing is close enough.
    """
    # FAISS requires shape (1, dim)
    if query_embedding.ndim == 1:
        query_embedding = np.expand_dims(query_embedding, axis=0)

    distances, indices = index.search(query_embedding, top_k)

    results = []
    for dist, idx in zip(distances[0], indices[0]):
        # idx == -1 means FAISS found fewer results than top_k (index too small)
        if idx == -1 or idx >= len(chunks):
            continue
        # Drop chunks that are too semantically distant
        if dist > score_threshold:
            continue
        results.append(chunks[idx])

    return results
