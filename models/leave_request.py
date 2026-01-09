
from datetime import datetime
from pydantic import BaseModel, Field

class LeaveRequest(BaseModel):
    employee_id: str
    employee_name: str
    leave_type: str
    start_date: str
    end_date: str
    number_of_days: int
    reason: str
    leave_status: str = "Pending"
    requested_on: str = Field(default_factory=lambda: datetime.now().strftime("%Y-%m-%d"))