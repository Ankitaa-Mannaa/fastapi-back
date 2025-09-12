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
    type: Optional[str] = None   # appointment/emailing/telephony (Stats Page)
    status: str                  # online/offline

class AgentOut(AgentBase):
    id: int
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
class AIBrainOut(BaseModel):
    id: int
    user_id: int
    website_sources: int
    files: int
    snippets: int
    status: str    # active / inactive
    class Config:
        orm_mode = True

class FileOut(BaseModel):
    id: int
    user_id: int
    name: str
    type: str
    uploaded: datetime
    class Config:
        orm_mode = True

class SnippetOut(BaseModel):
    id: int
    user_id: int
    content: str
    class Config:
        orm_mode = True

class SourceOut(BaseModel):
    id: int
    user_id: int
    url: str
    added_at: datetime
    class Config:
        orm_mode = True


# =========================================================
# BILLING (Billing & Subscription Page)
# =========================================================
class BillingOut(BaseModel):
    id: int
    user_id: int
    user_name: str   # <-- added for list
    call_credit: int
    email_credit: int
    message_credit: int
    current_plan: str
    renewal_date: datetime
    status: str      # active / inactive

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
