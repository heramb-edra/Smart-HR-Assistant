import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    # OpenAI
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
    OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-5-mini")
    OPENAI_EMBEDDING_MODEL = os.getenv("OPENAI_EMBEDDING_MODEL", "text-embedding-3-small")
    
    # Supabase
    SUPABASE_URL = os.getenv("SUPABASE_URL")
    SUPABASE_KEY = os.getenv("SUPABASE_KEY")
    SUPABASE_PASSWORD = os.getenv("SUPABASE_PASSWORD")
    VECTOR_TABLE_NAME = os.getenv("VECTOR_TABLE_NAME", "company_documents")
    COMPANY_DOCS_PATH = os.getenv("COMPANY_DOCS_PATH", "./company_docs")
    
    # Google Sheets
    GOOGLE_SHEETS_CREDENTIALS_FILE = os.getenv("GOOGLE_SHEETS_CREDENTIALS_FILE", "google-credentials.json")
    LEAVE_TRACKER_SHEET_ID = os.getenv("LEAVE_TRACKER_SHEET_ID")
    FEEDBACK_SHEET_ID = os.getenv("FEEDBACK_SHEET_ID")

config = Config()