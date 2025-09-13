from sqlalchemy import Column, Integer, String, Boolean, DateTime
from database import Base

class Users(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    firstName = Column(String(50))
    lastName = Column(String(50))
    phoneNumber = Column(String(20))
    image = Column(String(255))
    email = Column(String(100), unique=True, index=True, nullable=False)
    password = Column(String(255))
    city = Column(String(30))
    company = Column(String(50))
    country = Column(String(50))
    role = Column(String(20))
    subscriptionType = Column(String(20))
    countryCode = Column(String(20))
    paymentId = Column(String(100))
    activeProfile = Column(Boolean)
    isProfileComplete = Column(Boolean)
    stripeCustomerId = Column(String(50))
    subscriptionStatus = Column(String(50))
    subscriptionId = Column(String(100))
    refreshToken = Column(String(255))
    isDeleted = Column(Boolean)
    otp = Column(String(6))
    subscriptionEndDate = Column(DateTime)
    subscriptionStartDate = Column(DateTime)
    subscriptionUpdatedAt = Column(DateTime)
    language = Column(String)
    created_at = Column(DateTime)
    subscriptionDurationType = Column(String)
