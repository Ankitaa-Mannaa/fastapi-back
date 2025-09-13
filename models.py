from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.orm import relationship
from database import Base



class Health(Base):
    __tablename__ = "health"
    id = Column(Integer, primary_key=True, index=True)
    failed_integrations = Column(Integer)
    long_response_delays = Column(Integer)
    created_at = Column(DateTime)


class Log(Base):
    __tablename__ = "logs"
    id = Column(Integer, primary_key=True, index=True)
    user_name = Column(String(100))
    agent_name = Column(String(100))
    date = Column(DateTime)
    type = Column(String(50))  # Email/Call/Conversation
    description = Column(String(200))
    