from sqlalchemy import Column, Integer, String, Boolean, ForeignKey, DateTime
from database import Base
from users.models import Users


class PhoneAgent(Base):
    __tablename__ = "phone_agent"
    id = Column(Integer, primary_key=True, index=True)
    agent_name = Column(String)
    language = Column(String)
    status = Column(Boolean)  # True = online, False = offline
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
    from_contact_number = Column(String(20), nullable=False)
    contact_number = Column(String(20), nullable=False)
    result = Column(String(50), nullable=False)
    created_at = Column(String)  # stored as varchar in DB
