from services.sheets_client import SheetsClient
from models.feedback import Feedback
from openai import OpenAI
from config import config
import json

class FeedbackAgent:
    def __init__(self):
        self.sheets_client = SheetsClient()
        self.openai = OpenAI(api_key=config.OPENAI_API_KEY)

    def collect_feedback(self, feedback_text):
        response = self.openai.chat.completions.create(
            model=config.OPENAI_MODEL,
            messages=[
                {"role": "system", "content": """You analyze employee feedback for HR purposes.

    Task: Analyze sentiment and generate action items, return as JSON with:
    - sentiment: "Positive", "Negative", or "Neutral"
    - action_items: single string with 1-3 actions for HR separated by semicolons

    Rules:
    - sentiment must be exactly one of the three values
    - action_items must be ONE string (not array)
    - Be objective in sentiment classification
    - Make action items specific and actionable

    Examples:
    <example>
    Feedback: "Great workplace culture!"
    Output: {"sentiment": "Positive", "action_items": "Continue current workplace initiatives; Share positive feedback with team"}
    </example>

    <example>
    Feedback: "The cafeteria food is terrible"
    Output: {"sentiment": "Negative", "action_items": "Conduct food quality survey; Review cafeteria vendor contract; Explore alternative catering options"}
    </example>

    Now analyze the feedback below."""},
                {"role": "user", "content": feedback_text}
            ],
            response_format={"type": "json_object"}
        )
        
        analysis = json.loads(response.choices[0].message.content)
        
        action_items = analysis.get('action_items', '')
        if isinstance(action_items, list):
            action_items = '; '.join(action_items)
        
        feedback = Feedback(
            feedback_text=feedback_text,
            sentiment=analysis['sentiment'],
            action_items=action_items
        )
        
        self.sheets_client.write_feedback(feedback)
        
        return f"Thank you for your feedback! Your input has been recorded anonymously. Sentiment: {feedback.sentiment}"