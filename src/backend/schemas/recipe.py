from pydantic import BaseModel
from typing import Optional, List
from .category import CategoryResponse
from .tag import TagResponse
from .user import UserResponse


class RecipeBase(BaseModel):
    title: str
    description: Optional[str] = None
    prep_time: Optional[int] = None
    cook_time: Optional[int] = None
    servings: Optional[int] = None
    difficulty: Optional[str] = None
    image_url: Optional[str] = None


class RecipeCreate(RecipeBase):
    category_ids: List[int] = []
    tag_ids: List[int] = []


class RecipeUpdate(RecipeBase):
    category_ids: List[int] = []
    tag_ids: List[int] = []


class Recipe(RecipeBase):
    id: int
    author_id: int
    author: Optional[UserResponse] = None
    categories: List[CategoryResponse] = []
    tags: List[TagResponse] = []

    class Config:
        from_attributes = True
