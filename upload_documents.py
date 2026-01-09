from services.supabase_client import SupabaseClient
from pathlib import Path
from config import config
from pypdf import PdfReader

def extract_text_from_pdf(pdf_path):
    reader = PdfReader(pdf_path)
    text = ""
    for page in reader.pages:
        text += page.extract_text() + "\n"
    return text

def upload_documents():
    client = SupabaseClient()
    docs_path = Path(config.COMPANY_DOCS_PATH)
    
    for doc_file in list(docs_path.glob("*.pdf")) + list(docs_path.glob("*.txt")):
        print(f"Uploading {doc_file.name}...")
        
        if doc_file.suffix == '.pdf':
            content = extract_text_from_pdf(doc_file)
        else:
            with open(doc_file, 'r') as f:
                content = f.read()
        
        client.store_document(content, {"filename": doc_file.name})
    
    print("All documents uploaded!")

if __name__ == "__main__":
    upload_documents()