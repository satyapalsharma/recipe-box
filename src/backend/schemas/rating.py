from pydantic import BaseModel
from datetime import datetime

class RatingBase(BaseModel):
    value: int

class RatingCreate(RatingBase):
    recipe_id: int

class Rating(RatingBase):
    id: int
    recipe_id: int
    user_id: int
    created_at: datetime
    
    class Config:
        from_attributes = True
