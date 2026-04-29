from transformers import AutoTokenizer

# Loaded once at import time — not on every call.
# Must match the embedding model in embedder.py (all-MiniLM-L6-v2).
_TOKENIZER = AutoTokenizer.from_pretrained("sentence-transformers/all-MiniLM-L6-v2")


def chunk_documents(documents, chunk_size=400, chunk_overlap=80):
    """
    Split each document into overlapping token-based chunks.

    Args:
        documents:    List of dicts with keys 'text' and 'metadata'.
        chunk_size:   Max tokens per chunk (default 400).
        chunk_overlap: Tokens shared between adjacent chunks (default 80).

    Returns:
        List of chunk dicts, each with 'text' and 'metadata'.
    """
    chunks = []

    for doc in documents:
        text = doc["text"]
        metadata = doc["metadata"]

        # Encode to token IDs (no special tokens — we only want content tokens)
        tokens = _TOKENIZER.encode(text, add_special_tokens=False)

        start = 0
        while start < len(tokens):
            end = min(start + chunk_size, len(tokens))
            chunk_tokens = tokens[start:end]
            chunk_text = _TOKENIZER.decode(chunk_tokens, skip_special_tokens=True)

            chunks.append({
                "text": chunk_text,
                "metadata": metadata
            })

            # Stop if this chunk reached the end of the document
            if end == len(tokens):
                break

            # Slide forward by (chunk_size - overlap) to create the next window
            start += (chunk_size - chunk_overlap)

    return chunks
