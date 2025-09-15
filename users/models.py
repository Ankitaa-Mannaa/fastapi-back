from sqlalchemy import Column, Integer, String, Boolean, DateTime
from database import Base

class Users(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    firstName = Column("firstName", String(50))
    lastName = Column("lastName", String(50))
    phoneNumber = Column("phoneNumber", String(20))
    image = Column("image", String(255))
    email = Column("email", String(100), unique=True, index=True, nullable=False)
    password = Column("password", String(255))
    city = Column("city", String(30))
    company = Column("company", String(50))
    country = Column("country", String(50))
    role = Column("role", String(20))
    subscriptionType = Column("subscriptionType", String(20))
    subscriptionStatus = Column("subscriptionStatus", String(50))
    subscriptionId = Column("subscriptionId", String(100))
    subscriptionEndDate = Column("subscriptionEndDate", DateTime)
    subscriptionStartDate = Column("subscriptionStartDate", DateTime)
    subscriptionUpdatedAt = Column("subscriptionUpdatedAt", DateTime)
    subscriptionDurationType = Column("subscriptionDurationType", String)
    countryCode = Column("countryCode", String(20))
    paymentId = Column("paymentId", String(100))
    activeProfile = Column("activeProfile", Boolean)
    isProfileComplete = Column("isProfileComplete", Boolean)
    stripeCustomerId = Column("stripeCustomerId", String(50))
    refreshToken = Column("refreshToken", String(255))
    isDeleted = Column("isDeleted", Boolean)
    otp = Column("otp", String(6))
    language = Column("language", String)
    created_at = Column("created_at", DateTime)
