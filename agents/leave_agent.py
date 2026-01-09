from services.sheets_client import SheetsClient
from models.leave_request import LeaveRequest
from openai import OpenAI
from config import config
from datetime import datetime
import json

class LeaveAgent:
    def __init__(self):
        self.sheets_client = SheetsClient()
        self.openai = OpenAI(api_key=config.OPENAI_API_KEY)

    def process_leave_request(self, user_message):
        today = datetime.now().strftime("%Y-%m-%d")
        
        response = self.openai.chat.completions.create(
            model=config.OPENAI_MODEL,
            messages=[
                {"role": "system", "content": f"""You extract leave request information from employee messages.

Today's date: {today}

Task: Extract available fields and return as JSON. Mark missing required fields as null.

Required fields:
- start_date (YYYY-MM-DD format) - REQUIRED
- end_date (YYYY-MM-DD format) - REQUIRED
- leave_type ("Sick", "Casual", or "Vacation") - (decide from context) - REQUIRED
- reason (brief text) - REQUIRED
- employee_id
- employee_name
- number_of_days (calculate if dates available)

Rules:
- Convert relative dates to absolute dates (e.g., "tomorrow" → calculate from {today})
- If dates mentioned but not leave_type, infer: health = "Sick", personal = "Casual", vacation = "Vacation"
- If information is missing, set it as null (not default values)
- number_of_days = (end_date - start_date + 1) if both dates available

Return JSON with all fields, using null for missing required information."""},
                {"role": "user", "content": user_message}
            ],
            response_format={"type": "json_object"}
        )
        
        details = json.loads(response.choices[0].message.content)
        
        missing_fields = []
        if not details.get('start_date'):
            missing_fields.append('start date')
        if not details.get('end_date'):
            missing_fields.append('end date')
        if not details.get('leave_type'):
            missing_fields.append('leave type (Sick/Casual/Vacation)')
        if not details.get('reason'):
            missing_fields.append('reason for leave')
        if not details.get('employee_id'):
            missing_fields.append('employee ID')
        if not details.get('employee_name'):
            missing_fields.append('employee name')

        if missing_fields:
            return f"I need a few more details to process your leave request. Please provide:\n- " + "\n- ".join(missing_fields)
        
        leave_request = LeaveRequest(
            employee_id=details.get('employee_id'),
            employee_name=details.get('employee_name'),
            leave_type=details.get('leave_type'),
            start_date=details.get('start_date'),
            end_date=details.get('end_date'),
            number_of_days=details.get('number_of_days', 1),
            reason=details.get('reason')
        )
        
        self.sheets_client.write_leave_request(leave_request)
        
        return f"Leave request submitted successfully!\n\nDetails:\n- Employee: {leave_request.employee_name}\n- Type: {leave_request.leave_type}\n- Duration: {leave_request.start_date} to {leave_request.end_date} ({leave_request.number_of_days} days)\n- Status: {leave_request.leave_status}"