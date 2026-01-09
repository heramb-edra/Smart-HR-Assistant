from services.supabase_client import SupabaseClient
from openai import OpenAI
from config import config
class RAGAgent:
    def __init__(self):
        self.supabase_client = SupabaseClient()
        self.openai = OpenAI(api_key=config.OPENAI_API_KEY)

    def answer_policy_question(self, question):
        similar_docs = self.supabase_client.search_similar(question, limit=3)
        
        if not similar_docs:
            return "I don't have information about that policy. Please contact HR directly."
        
        context = "\n\n".join([doc['content'] for doc in similar_docs])
        
        response = self.openai.chat.completions.create(
            model=config.OPENAI_MODEL,
            messages=[
                {"role": "system", "content": f"""You are an HR policy assistant helping employees understand company policies.

    Tone: Professional yet friendly and approachable.

    Rules:
    - Answer based ONLY on the provided policy context
    - If the policy context doesn't contain the answer, say "I don't have that information in our policy documents"
    - Keep answers clear and concise
    - Quote specific policy details when relevant

    Context:
    <policy_context>
    {context}
    </policy_context>

    Task: Answer the employee's policy question using only the context above."""},
                {"role": "user", "content": question}
            ]
        )
        
        return response.choices[0].message.content