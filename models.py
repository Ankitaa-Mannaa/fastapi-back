from sqlalchemy import Column, Integer, String, Boolean, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from .database import Base

class Users(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    firstName = Column(String(100))
    lastName = Column(String(100))
    email = Column(String(120), unique=True, index=True)
    subscriptionType = Column(String(50))
    activeProfile = Column(Boolean)
    isDeleted = Column(Boolean) # active, inactive, deleted, subscribed


class PhoneAgent(Base):
    __tablename__ = "phone_agent"
    id = Column(Integer, primary_key=True, index=True)
    agent_name = Column(String)
    language = Column(String)
    status = Column(Boolean)
    voice = Column(String)
    phone_number = Column(String)
    user_id = Column(Integer, ForeignKey("users.id"))


class AppointmentSetter(Base):
    __tablename__ = "appointment_setter"
    id = Column(Integer, primary_key=True, index=True)
    agent_name = Column(String(100))
    user_id = Column(Integer, ForeignKey("users.id"))
    calendar_id = Column(String(100))
    is_active = Column(Boolean)


class EmailCampaign(Base):
    __tablename__ = "email_campaign"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))


class EmailContent(Base):
    __tablename__ = "email_content"
    id = Column(Integer, primary_key=True, index=True)
    campaign_id = Column(Integer, ForeignKey("email_campaign.id"))
    content = Column(String)
    is_sent = Column(Boolean)
    status = Column(String(50))


class CallRecord(Base):
    __tablename__ = "call_record"
    id = Column(Integer, primary_key=True, index=True)
    agent_id = Column(Integer, ForeignKey("phone_agent.id"))
    from_contact_number = Column(String(20))
    contact_number = Column(String(20))
    result = Column(String(50))
    created_at = Column(DateTime)
   

class Activity(Base):
    __tablename__ = "activities"
    id = Column(Integer, primary_key=True, index=True)
    type = Column(String(50))    # message/email/call
    count = Column(Integer)
    created_at = Column(DateTime)

class Health(Base):
    __tablename__ = "health"
    id = Column(Integer, primary_key=True, index=True)
    failed_integrations = Column(Integer)
    long_response_delays = Column(Integer)
    created_at = Column(DateTime)


class KnowledgeBase(Base):
    __tablename__ = "knowledge_base"
    id = Column(Integer, primary_key=True, index=True)
    data = Column(String)              # text or snippet
    data_type = Column(String(50))     # file / snippet / source / website
    path = Column(String(255))         # file path or URL
    user_id = Column(Integer, ForeignKey("users.id"))


class Log(Base):
    __tablename__ = "logs"
    id = Column(Integer, primary_key=True, index=True)
    user_name = Column(String(100))
    agent_name = Column(String(100))
    date = Column(DateTime)
    type = Column(String(50))  # Email/Call/Conversation
    description = Column(String(200))
    