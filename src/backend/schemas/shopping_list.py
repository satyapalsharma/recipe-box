from pydantic import BaseModel
from datetime import datetime
from typing import Optional, List

class ShoppingListBase(BaseModel):
    name: str
    quantity: float
    unit: str
    recipe_id: Optional[int] = None

class ShoppingListCreate(ShoppingListBase):
    pass

class ShoppingListItem(ShoppingListBase):
    id: int
    user_id: int
    is_purchased: bool
    created_at: datetime
    
    class Config:
        from_attributes = True

class ShoppingListGenerateRequest(BaseModel):
    recipe_ids: List[int]

class ShoppingListGenerateItem(BaseModel):
    name: str
    quantity: Optional[float] = None
    unit: Optional[str] = None

class ShoppingListGenerateResponse(BaseModel):
    items: List[ShoppingListGenerateItem]
