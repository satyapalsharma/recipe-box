from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class NutritionalInfoBase(BaseModel):
    calories: Optional[float] = None
    protein: Optional[float] = None
    carbohydrates: Optional[float] = None
    fat: Optional[float] = None
    fiber: Optional[float] = None
    sugar: Optional[float] = None
    sodium: Optional[float] = None

class NutritionalInfoCreate(NutritionalInfoBase):
    recipe_id: int

class NutritionalInfoUpdate(NutritionalInfoBase):
    pass

class NutritionalInfo(NutritionalInfoBase):
    id: int
    recipe_id: int
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True
