from sentence_transformers import SentenceTransformer

def get_embedder():
    # Initialize and return the embedder model
    model = SentenceTransformer("all-MiniLM-L6-v2")
    return model

def embed_texts(model, texts, batch_size=32):
    # Batch embeddings are automatically handled by sentence-transformers
    # when passing a list of texts and setting batch_size
    embeddings = model.encode(texts, batch_size=batch_size, show_progress_bar=True, convert_to_numpy=True)
    return embeddings
