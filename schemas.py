from pydantic import BaseModel
from typing import Optional
from datetime import datetime

# =========================================================
# USERS (User Management Page)
# =========================================================
class UserBase(BaseModel):
    name: str
    email: str
    business_name: Optional[str] = None
    location: Optional[str] = None
    status: str   # active / inactive / deleted / subscribed

class UserUpdate(BaseModel):
    name: Optional[str]
    email: Optional[str]
    business_name: Optional[str]
    location: Optional[str]
    status: Optional[str]

class UserOut(UserBase):
    id: int
    class Config:
        orm_mode = True


# =========================================================
# AGENTS (Stats Page + Agent Monitoring Page)
# =========================================================
class AgentBase(BaseModel):
    name: str
    status: str   # online/offline
    type: Optional[str] = None  # appointment/emailing/telephony (Stats Page)

class AgentOut(AgentBase):
    id: int
    appointments: Optional[int] = 0
    calls_handled: Optional[int] = 0
    emails_sent: Optional[int] = 0
    users: Optional[int] = 0  
    class Config:
        orm_mode = True


# =========================================================
# ACTIVITIES (Stats Page)
# =========================================================
class ActivityOut(BaseModel):
    id: int
    type: str         # message/email/call
    count: int
    created_at: Optional[datetime]
    class Config:
        orm_mode = True


# =========================================================
# HEALTH (Stats Page)
# =========================================================
class HealthOut(BaseModel):
    id: int
    failed_integrations: int
    long_response_delays: int
    created_at: Optional[datetime]
    class Config:
        orm_mode = True


# =========================================================
# AI BRAIN (AI Brain Management Page)
# =========================================================
class KnowledgeBaseOut(BaseModel):
    id: int
    user_id: int
    data: str | None
    data_type: str
    path: str | None

    class Config:
        orm_mode = True


# =========================================================
# BILLING (Billing & Subscription Page)
# =========================================================
class BillingOut(BaseModel):
    id: int
    user_id: int
    user_name: str
    subscription_type: str
    subscription_status: str
    subscription_start: datetime
    subscription_end: datetime
    subscription_duration: str

    class Config:
        orm_mode = True


# =========================================================
# LOGS (Logs & Troubleshooting Page)
# =========================================================
class LogOut(BaseModel):
    id: int
    user_name: str
    agent_name: str
    date: datetime
    type: str           # Email / Call / Conversation
    description: str
    class Config:
        orm_mode = True
