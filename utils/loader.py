import os
from pypdf import PdfReader
from docx import Document

def load_documents(docs_dir):
    documents = []
    
    for filename in os.listdir(docs_dir):
        filepath = os.path.join(docs_dir, filename)
        
        if filename.endswith('.pdf'):
            reader = PdfReader(filepath)
            for page_num, page in enumerate(reader.pages):
                text = page.extract_text()
                if text and text.strip():
                    documents.append({
                        "text": text.strip(),
                        "metadata": {
                            "filename": filename,
                            "page_or_section": f"Page {page_num + 1}"
                        }
                    })
        
        elif filename.endswith('.docx'):
            doc = Document(filepath)
            # Grouping paragraphs roughly to avoid too small text blocks
            full_text = []
            for para in doc.paragraphs:
                if para.text.strip():
                    full_text.append(para.text.strip())
            
            if full_text:
                documents.append({
                    "text": "\n".join(full_text),
                    "metadata": {
                        "filename": filename,
                        "page_or_section": "Document Body"
                    }
                })
        
        elif filename.endswith('.txt'):
            with open(filepath, 'r', encoding='utf-8') as f:
                text = f.read()
                if text.strip():
                    documents.append({
                        "text": text.strip(),
                        "metadata": {
                            "filename": filename,
                            "page_or_section": "Full Document"
                        }
                    })
    
    return documents
