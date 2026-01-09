
from pydantic import BaseModel

class Feedback(BaseModel):
    feedback_text: str
    sentiment: str
    action_items: str