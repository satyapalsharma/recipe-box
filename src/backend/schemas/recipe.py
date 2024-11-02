from typing import List, Optional
from pydantic import BaseModel
from .comment import CommentResponse


class RecipeBase(BaseModel):
    title: str
    description: Optional[str] = None
    instructions: str
    prep_time: Optional[int] = None
    cook_time: Optional[int] = None
    servings: Optional[int] = None
    difficulty: Optional[str] = None
    image_url: Optional[str] = None
    category_id: Optional[int] = None
    author_id: Optional[int] = None


class RecipeCreate(RecipeBase):
    pass


class RecipeUpdate(RecipeBase):
    title: Optional[str] = None
    description: Optional[str] = None
    instructions: Optional[str] = None
    prep_time: Optional[int] = None
    cook_time: Optional[int] = None
    servings: Optional[int] = None
    difficulty: Optional[str] = None
    image_url: Optional[str] = None
    category_id: Optional[int] = None


class Recipe(RecipeBase):
    id: int
    comments: List[CommentResponse] = []
    comment_count: int = 0

    class Config:
        from_attributes = True
