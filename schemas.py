from pydantic import BaseModel
from typing import Optional
from datetime import datetime

# USER
class UserCreate(BaseModel):
    username: str
    password: str

class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"

# PROJECT
class ProjectCreate(BaseModel):
    name: str
    description: Optional[str] = None

class ProjectOut(BaseModel):
    id: int
    name: str
    description: Optional[str]
    class Config:
        from_attributes = True

# CHAT
class ChatRequest(BaseModel):
    text: str

class ChatMessageOut(BaseModel):
    id: int
    project_id: int
    role: str
    content: str
    timestamp: Optional[datetime]
    class Config:
        from_attributes = True

# FILE
class FileOut(BaseModel):
    id: int
    filename: str
    path: str
    project_id: int
    class Config:
        from_attributes = True
