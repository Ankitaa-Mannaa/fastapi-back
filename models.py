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


class Agent(Base):
    __tablename__ = "agents"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100))
    users = Column(Integer)          
    appointments = Column(Integer)   
    emails_sent = Column(Integer)    
    calls_handled = Column(Integer)  
    status = Column(String(50))   


class PhoneAgent(Base):
    __tablename__ = "phone_agent"
    id = Column(Integer, primary_key=True, index=True)
    agent_name = Column(String(100))
    status = Column(Boolean)  # true=Online, false=Offline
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

class AIBrain(Base):
    __tablename__ = "ai_brain"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    website_sources = Column(Integer)
    files = Column(Integer)
    snippets = Column(Integer)
    status = Column(String(50))  # active/inactive

class File(Base):
    __tablename__ = "files"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), index=True)
    name = Column(String(200))
    type = Column(String(50))   # PDF, DOCX, etc.
    uploaded = Column(DateTime)

class Snippet(Base):
    __tablename__ = "snippets"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    content = Column(String)

class Source(Base):
    __tablename__ = "sources"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    url = Column(String(500))
    added_at = Column(DateTime)


class Billing(Base):
    __tablename__ = "billing"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    call_credit = Column(Integer)
    email_credit = Column(Integer)
    message_credit = Column(Integer)
    current_plan = Column(String(50))
    renewal_date = Column(DateTime)
    status = Column(String(50))  # active/inactive

class Log(Base):
    __tablename__ = "logs"
    id = Column(Integer, primary_key=True, index=True)
    user_name = Column(String(100))
    agent_name = Column(String(100))
    date = Column(DateTime)
    type = Column(String(50))  # Email/Call/Conversation
    description = Column(String(200))