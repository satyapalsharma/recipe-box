from pydantic import BaseModel, field_validator
from datetime import datetime
from typing import Optional, List
from src.backend.schemas.category import Category
from src.backend.schemas.tag import Tag
from src.backend.schemas.user import User

class RecipeBase(BaseModel):
    title: str
    ingredients: List[str]
    instructions: str
    cooking_time_minutes: int
    description: Optional[str] = None
    prep_time: Optional[int] = None
    cook_time: Optional[int] = None
    servings: Optional[int] = None
    difficulty: Optional[str] = None
    image_url: Optional[str] = None
    source_url: Optional[str] = None
    ingredients: List[str] = []

    @field_validator('cooking_time_minutes')
    @classmethod
    def cooking_time_must_be_positive(cls, v):
        if v is not None and v <= 0:
            raise ValueError('cooking_time_minutes must be greater than 0')
        return v

    @field_validator('ingredients')
    @classmethod
    def ingredients_must_not_be_empty(cls, v):
        if v is not None and not v:
            raise ValueError('ingredients must not be empty')
        return v

class RecipeCreate(RecipeBase):
    category_ids: Optional[List[int]] = []
    tag_ids: Optional[List[int]] = []

class RecipeUpdate(RecipeBase):
    title: Optional[str] = None
    ingredients: Optional[List[str]] = None
    instructions: Optional[str] = None
    cooking_time_minutes: Optional[int] = None
    description: Optional[str] = None
    prep_time: Optional[int] = None
    cook_time: Optional[int] = None
    servings: Optional[int] = None
    difficulty: Optional[str] = None
    image_url: Optional[str] = None
    source_url: Optional[str] = None
    category_ids: Optional[List[int]] = None
    tag_ids: Optional[List[int]] = None

class Recipe(RecipeBase):
    id: int
    user_id: int
    user: User
    categories: List[Category] = []
    tags: List[Tag] = []
    created_at: datetime
    updated_at: datetime
    average_rating: Optional[float] = None
    rating_count: int = 0
    
    class Config:
        from_attributes = True
