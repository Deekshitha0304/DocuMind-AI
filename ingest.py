import os
import faiss
import pickle
from dotenv import load_dotenv

from utils.loader import load_documents
from utils.chunker import chunk_documents
from utils.embedder import get_embedder, embed_texts

def main():
    load_dotenv()
    
    docs_dir = "docs"
    vectorstore_dir = "vectorstore"
    
    os.makedirs(vectorstore_dir, exist_ok=True)
    
    print("Starting document ingestion process...")
    print("Loading documents...")
    documents = load_documents(docs_dir)
    print(f"Loaded {len(documents)} document pieces.")
    
    print("Chunking documents...")
    chunks = chunk_documents(documents, chunk_size=400, chunk_overlap=80)
    print(f"Created {len(chunks)} chunks.")
    
    if not chunks:
        print("No content to index.")
        return
        
    print("Initializing embedding model...")
    model = get_embedder()
    
    print("Generating embeddings (this may take a moment)...")
    texts = [chunk["text"] for chunk in chunks]
    embeddings = embed_texts(model, texts, batch_size=32)
    
    print("Creating FAISS index...")
    dimension = embeddings.shape[1]
    index = faiss.IndexFlatL2(dimension)
    index.add(embeddings)
    
    print("Saving index and metadata...")
    faiss.write_index(index, os.path.join(vectorstore_dir, "faiss_index.bin"))
    with open(os.path.join(vectorstore_dir, "metadata.pkl"), "wb") as f:
        pickle.dump(chunks, f)
        
    print("Indexing complete. Vector store persisted locally in 'vectorstore' directory.")

if __name__ == "__main__":
    main()
