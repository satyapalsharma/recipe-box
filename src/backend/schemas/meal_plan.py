from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class MealPlanBase(BaseModel):
    date: str
    meal_type: str
    recipe_id: int

class MealPlanCreate(MealPlanBase):
    pass

class MealPlan(MealPlanBase):
    id: int
    user_id: int
    created_at: datetime
    
    class Config:
        from_attributes = True
