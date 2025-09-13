from sqlalchemy import Column, Integer, String, ForeignKey
from database import Base
from users.models import Users

class KnowledgeBase(Base):
    __tablename__ = "knowledge_base"
    id = Column(Integer, primary_key=True, index=True)
    data = Column(String)
    data_type = Column(String)  # "snippet", "website", "files"
    path = Column(String)       # for files
    user_id = Column(Integer, ForeignKey("users.id"))
