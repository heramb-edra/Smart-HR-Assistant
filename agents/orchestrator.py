from openai import OpenAI
from config import config
from agents.rag_agent import RAGAgent
from agents.leave_agent import LeaveAgent
from agents.feedback_agent import FeedbackAgent
import json

class OrchestratorAgent:
    def __init__(self):
        self.openai = OpenAI(api_key=config.OPENAI_API_KEY)
        self.rag_agent = RAGAgent()
        self.leave_agent = LeaveAgent()
        self.feedback_agent = FeedbackAgent()
        self.conversation_history = []
        
        self.tools = [
            {
                "type": "function",
                "function": {
                    "name": "answer_policy_question",
                    "description": "Answer questions about company policies, benefits, remote work, leave policies, holidays, etc.",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "question": {"type": "string", "description": "The policy question to answer"}
                        },
                        "required": ["question"]
                    }
                }
            },
            {
                "type": "function",
                "function": {
                    "name": "process_leave_request",
                    "description": "Process employee leave requests when they want to apply for time off",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "user_message": {"type": "string", "description": "The complete leave request message"}
                        },
                        "required": ["user_message"]
                    }
                }
            },
            {
                "type": "function",
                "function": {
                    "name": "collect_feedback",
                    "description": "Collect and record anonymous employee feedback about workplace, culture, facilities, or suggestions",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "feedback_text": {"type": "string", "description": "The feedback message from the employee"}
                        },
                        "required": ["feedback_text"]
                    }
                }
            }
        ]

    def chat(self, user_message):
        self.conversation_history.append({"role": "user", "content": user_message})
        
        messages = [
            {
                "role": "system",
                "content": """You are HR Bot, an intelligent HR assistant for employees.

Your role: Help employees by routing their requests to specialized functions.

Capabilities:
1. Answer policy questions (leave, remote work, benefits, holidays)
2. Process leave applications
3. Collect anonymous feedback

Tone: Professional, helpful, and friendly.

Rules:
- Identify the employee's intent from their message
- Call the appropriate function based on intent
- Maintain conversation context across multiple messages
- If collecting information over multiple turns, pass ALL accumulated information to the function
- Always acknowledge what action you're taking

Examples:
<example>
Employee: "What's the leave policy?"
Action: Call answer_policy_question
</example>

<example>
Employee: "I need leave"
You: "I can help with that. What dates do you need?"
Employee: "Jan 15 to Jan 20"
Action: Call process_leave_request with complete context
</example>

Now help the employee with their request."""
            }
        ] + self.conversation_history

        response = self.openai.chat.completions.create(
            model=config.OPENAI_MODEL,
            messages=messages,
            tools=self.tools
        )

        if response.choices[0].message.tool_calls:
            tool_call = response.choices[0].message.tool_calls[0]
            function_name = tool_call.function.name
            arguments = json.loads(tool_call.function.arguments)

            if function_name == "answer_policy_question":
                result = self.rag_agent.answer_policy_question(arguments['question'])
            elif function_name == "process_leave_request":
                full_context = "\n".join([msg['content'] for msg in self.conversation_history])
                result = self.leave_agent.process_leave_request(full_context)
            elif function_name == "collect_feedback":
                result = self.feedback_agent.collect_feedback(arguments['feedback_text'])
            
            self.conversation_history.append({"role": "assistant", "content": result})
            return result
        else:
            result = response.choices[0].message.content
            self.conversation_history.append({"role": "assistant", "content": result})
            return result