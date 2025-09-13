from pydantic import BaseModel
from typing import Optional

class AgentBase(BaseModel):
    name: str
    status: str   # "Online"/"Offline"
    type: Optional[str] = None

class AgentOut(AgentBase):
    id: int
    appointments: Optional[int] = 0
    calls_handled: Optional[int] = 0
    emails_sent: Optional[int] = 0
    users: Optional[int] = 0

    class Config:
        orm_mode = True
