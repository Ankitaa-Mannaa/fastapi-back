from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.sql import func
from sqlalchemy.dialects.postgresql import ARRAY, JSONB
from database import Base


class AccountChatHistory(Base):
    __tablename__ = "account_chat_history"

    id = Column(Integer, primary_key=True, index=True)
    thread_id = Column(String)
    chat_history = Column(ARRAY(JSONB))   # jsonb[]
    name = Column(String, nullable=False)
    user_id = Column(Integer, ForeignKey("users.id"))
    created_at = Column(DateTime(timezone=True))
    updated_at = Column(DateTime(timezone=True))


class ContentCreationChatHistory(Base):
    __tablename__ = "content_creation_chat_history"

    id = Column(Integer, primary_key=True, index=True)
    thread_id = Column(String)
    chat_history = Column(ARRAY(JSONB))
    name = Column(String, nullable=False)
    user_id = Column(Integer, ForeignKey("users.id"))
    created_at = Column(DateTime(timezone=True))
    updated_at = Column(DateTime(timezone=True))


class CooChatHistory(Base):
    __tablename__ = "coo_chat_history"

    id = Column(Integer, primary_key=True, index=True)
    thread_id = Column(String)
    chat_history = Column(ARRAY(JSONB))
    name = Column(String, nullable=False)
    user_id = Column(Integer, ForeignKey("users.id"))
    created_at = Column(DateTime(timezone=True))
    updated_at = Column(DateTime(timezone=True))


class HrChatHistory(Base):
    __tablename__ = "hr_chat_history"

    id = Column(Integer, primary_key=True, index=True)
    thread_id = Column(String)
    chat_history = Column(ARRAY(JSONB))
    name = Column(String, nullable=False)
    user_id = Column(Integer, ForeignKey("users.id"))
    created_at = Column(DateTime(timezone=True))
    updated_at = Column(DateTime(timezone=True))


class SeoChatHistory(Base):
    __tablename__ = "seo_chat_history"

    id = Column(Integer, primary_key=True, index=True)
    thread_id = Column(String)
    chat_history = Column(ARRAY(JSONB))
    name = Column(String, nullable=False)
    user_id = Column(Integer, ForeignKey("users.id"))
    created_at = Column(DateTime(timezone=True))
    updated_at = Column(DateTime(timezone=True))
