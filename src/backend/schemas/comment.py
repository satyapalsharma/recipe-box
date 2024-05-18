from pydantic import BaseModel
from datetime import datetime
from typing import Optional
from src.backend.schemas.user import User

class CommentBase(BaseModel):
    content: str

class CommentCreate(CommentBase):
    recipe_id: int

class Comment(CommentBase):
    id: int
    recipe_id: int
    user_id: int
    user: User
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True
