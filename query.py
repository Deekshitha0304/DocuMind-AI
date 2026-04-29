import os
import warnings
from dotenv import load_dotenv

from utils.embedder import get_embedder
from utils.retriever import load_vectorstore, retrieve
from utils.generator import generate_answer

# Suppress HuggingFace/Transformers warnings for cleaner CLI output
warnings.filterwarnings("ignore")

def main():
    load_dotenv()
    
    print("Loading vector store...")
    try:
        index, chunks = load_vectorstore()
    except FileNotFoundError as e:
        print(f"Error: {e}")
        return

    print("Initializing embedder...")
    model = get_embedder()
    
    model_name = os.getenv("OLLAMA_MODEL", "llama3")
    ollama_url = os.getenv("OLLAMA_URL", "http://localhost:11434/api/generate")
    
    print()
    print("==============================")
    print("  DocuMind AI — Document Assistant")
    print("==============================")
    print()
    print("  Ask a question about your documents (loans, insurance, policies).")
    print("  Type 'exit' to quit.")
    print()
    
    while True:
        try:
            query = input("\n[?] Enter your query: ").strip()
            if query.lower() in ['exit', 'quit']:
                print("Exiting DocuMind AI. Goodbye!")
                break
                
            if not query:
                continue
                
            print("\n[~] Searching documents...")
            query_embedding = model.encode(query, convert_to_numpy=True)

            # Retrieve top 3 chunks only to reduce noise
            retrieved_chunks = retrieve(query_embedding, index, chunks, top_k=3)

            # ── Retrieved Context (Explainability) ─────────────────────────
            print("==============================")
            print("Retrieved Context (Top Matches)")
            print("==============================")
            for chunk in retrieved_chunks:
                meta = chunk["metadata"]
                preview = chunk["text"].replace("\n", " ").strip()[:120].capitalize() + ("..." if len(chunk["text"].replace("\n", " ").strip()) > 120 else "")
                print(f"\n[{meta['filename']} | {meta['page_or_section']}]")
                print(f"\n  * {preview}")
            print()

            print("[~] Generating answer...")
            answer, source_map = generate_answer(
                query=query,
                retrieved_chunks=retrieved_chunks,
                ollama_url=ollama_url,
                model=model_name
            )

            print("\n" + "=" * 30)
            print("Answer")
            print("=" * 6)
            print(answer)

            print("\n" + "=" * 30)
            print("Sources")
            print("=" * 52)
            if source_map and "This information is not available" not in answer:
                for filename, pages in source_map.items():
                    print(f"  {filename}:")
                    for page in pages:
                        print(f"    • {page}")
            else:
                print("  No relevant sources found.")
            print("=" * 30)
            
        except (KeyboardInterrupt, EOFError):
            print("\nExiting DocuMind AI. Goodbye!")
            break
        except Exception as e:
            print(f"\nAn error occurred: {e}")

if __name__ == "__main__":
    main()
