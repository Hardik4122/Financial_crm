from pydantic import BaseModel
from typing import List, Optional

class ChatRequest(BaseModel):
    session_id: str
    message: str

class Lead(BaseModel):
    name: str
    age: Optional[int] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    income_range: Optional[str] = None
    investment_experience: Optional[str] = None
    financial_goals: Optional[str] = None
    risk_tolerance: Optional[str] = None
    time_horizon: Optional[str] = None
    employment_status: Optional[str] = None 