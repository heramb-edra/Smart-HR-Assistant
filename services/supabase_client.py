from supabase import create_client
from openai import OpenAI
from config import config

class SupabaseClient:
    def __init__(self):
        self.supabase = create_client(config.SUPABASE_URL, config.SUPABASE_KEY)
        self.openai = OpenAI(api_key=config.OPENAI_API_KEY)

    def create_embedding(self, text):
        response = self.openai.embeddings.create(
            input=text,
            model=config.OPENAI_EMBEDDING_MODEL
        )
        return list(response.data[0].embedding)

    def store_document(self, content, metadata=None):
        embedding = self.create_embedding(content)
        self.supabase.table('documents').insert({
            'content': content,
            'embedding': embedding,
            'metadata': metadata or {}
        }).execute()

    def search_similar(self, query, limit=3):
        query_embedding = self.create_embedding(query)
        
        result = self.supabase.rpc('match_documents', {
            'query_embedding': query_embedding,
            'match_count': limit,
            'filter': {}
        }).execute()
        
        return result.data if result.data else []