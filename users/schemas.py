from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class UserBase(BaseModel):
    firstName: Optional[str] = None
    lastName: Optional[str] = None
    phoneNumber: Optional[str] = None
    image: Optional[str] = None
    email: str
    password: Optional[str] = None
    city: Optional[str] = None
    company: Optional[str] = None
    country: Optional[str] = None
    role: Optional[str] = None
    subscriptionType: Optional[str] = None
    countryCode: Optional[str] = None
    paymentId: Optional[str] = None
    activeProfile: Optional[bool] = None
    isProfileComplete: Optional[bool] = None
    stripeCustomerId: Optional[str] = None
    subscriptionStatus: Optional[str] = None
    subscriptionId: Optional[str] = None
    refreshToken: Optional[str] = None
    isDeleted: Optional[bool] = None
    otp: Optional[str] = None
    subscriptionEndDate: Optional[datetime] = None
    subscriptionStartDate: Optional[datetime] = None
    subscriptionUpdatedAt: Optional[datetime] = None
    language: Optional[str] = None
    created_at: Optional[datetime] = None
    subscriptionDurationType: Optional[str] = None


class UserUpdate(BaseModel):
    firstName: Optional[str] = None
    lastName: Optional[str] = None
    phoneNumber: Optional[str] = None
    image: Optional[str] = None
    email: Optional[str] = None
    password: Optional[str] = None
    city: Optional[str] = None
    company: Optional[str] = None
    country: Optional[str] = None
    role: Optional[str] = None
    subscriptionType: Optional[str] = None
    countryCode: Optional[str] = None
    paymentId: Optional[str] = None
    activeProfile: Optional[bool] = None
    isProfileComplete: Optional[bool] = None
    stripeCustomerId: Optional[str] = None
    subscriptionStatus: Optional[str] = None
    subscriptionId: Optional[str] = None
    refreshToken: Optional[str] = None
    isDeleted: Optional[bool] = None
    otp: Optional[str] = None
    subscriptionEndDate: Optional[datetime] = None
    subscriptionStartDate: Optional[datetime] = None
    subscriptionUpdatedAt: Optional[datetime] = None
    language: Optional[str] = None
    created_at: Optional[datetime] = None
    subscriptionDurationType: Optional[str] = None


class UserOut(BaseModel):
    id: int
    firstName: Optional[str] = None
    lastName: Optional[str] = None
    city: Optional[str] = None
    email: str
    name: Optional[str] = None
    status: Optional[str] = None

    class Config:
        orm_mode = True

