from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class BillingOut(BaseModel):
    id: int
    firstName: Optional[str] = None
    lastName: Optional[str] = None
    subscriptionType: Optional[str] = None
    subscriptionStatus: Optional[str] = None
    subscriptionStartDate: Optional[datetime] = None
    subscriptionEndDate: Optional[datetime] = None
    subscriptionDurationType: Optional[str] = None

    class Config:
        orm_mode = True

