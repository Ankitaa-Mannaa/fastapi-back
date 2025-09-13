from pydantic import BaseModel
from typing import Optional, List

class KnowledgeBaseOut(BaseModel):
    id: int
    data: Optional[str]
    data_type: str
    path: Optional[str]
    user_id: int

    class Config:
        orm_mode = True

class AIBrainUserOut(BaseModel):
    id: int
    name: str
    website_sources: int
    files: int
    snippets: int
    status: str

class AIBrainUserDetail(BaseModel):
    id: int
    name: str
    status: str
    files: List[KnowledgeBaseOut]
    snippets: List[KnowledgeBaseOut]
    sources: List[KnowledgeBaseOut]
