import gspread
from oauth2client.service_account import ServiceAccountCredentials
from config import config

class SheetsClient:
    def __init__(self):
        self.client = gspread.service_account(filename=config.GOOGLE_SHEETS_CREDENTIALS_FILE)

    def write_leave_request(self, leave_request):
        sheet = self.client.open_by_key(config.LEAVE_TRACKER_SHEET_ID).sheet1
        row = [
            leave_request.employee_id,
            leave_request.employee_name,
            leave_request.leave_type,
            leave_request.start_date,
            leave_request.end_date,
            leave_request.number_of_days,
            leave_request.leave_status,
            leave_request.requested_on,
            "", # Approval date
            leave_request.reason
        ]
        sheet.append_row(row)

    def write_feedback(self, feedback):
        sheet = self.client.open_by_key(config.FEEDBACK_SHEET_ID).sheet1
        row = [feedback.feedback_text, feedback.sentiment, feedback.action_items]
        sheet.append_row(row)