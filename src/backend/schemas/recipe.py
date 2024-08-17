from pydantic import BaseModel
from datetime import datetime
from typing import Optional, List, Any
from src.backend.schemas.category import Category
from src.backend.schemas.tag import Tag
from src.backend.schemas.user import User

class RecipeBase(BaseModel):
    title: str
    description: Optional[str] = None
    instructions: str
    prep_time: Optional[int] = None
    cook_time: Optional[int] = None
    servings: Optional[int] = None
    difficulty: Optional[str] = None
    image_url: Optional[str] = None
    source_url: Optional[str] = None
    ingredients: Optional[Any] = None

class RecipeCreate(RecipeBase):
    category_ids: Optional[List[int]] = []
    tag_ids: Optional[List[int]] = []

class RecipeUpdate(RecipeBase):
    category_ids: Optional[List[int]] = None
    tag_ids: Optional[List[int]] = None

class Recipe(RecipeBase):
    id: int
    user_id: int
    share_token: Optional[str] = None
    user: User
    categories: List[Category] = []
    tags: List[Tag] = []
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True
