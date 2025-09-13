from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class BillingBase(BaseModel):
    user_id: int
    user_name: str
    subscription_type: Optional[str] = None
    subscription_status: Optional[str] = None
    subscription_start: Optional[datetime] = None
    subscription_end: Optional[datetime] = None
    subscription_duration: Optional[str] = None

class BillingOut(BillingBase):
    id: int

    class Config:
        orm_mode = True
