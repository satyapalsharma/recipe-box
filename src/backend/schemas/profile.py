from pydantic import BaseModel
from datetime import datetime
from typing import Optional, List
from src.backend.schemas.recipe import Recipe

class RecipeSummary(BaseModel):
    id: int
    title: str
    description: Optional[str] = None
    image_url: Optional[str] = None
    created_at: datetime
    
    class Config:
        from_attributes = True

class UserProfile(BaseModel):
    username: str
    bio: Optional[str] = None
    avatar_url: Optional[str] = None
    recipe_count: int
    recipes: List[RecipeSummary] = []
    
    class Config:
        from_attributes = True

class ProfileUpdate(BaseModel):
    bio: Optional[str] = None
    avatar_url: Optional[str] = None
