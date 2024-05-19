from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from src.backend.database import get_db
from src.backend.schemas.shopping_list import ShoppingListCreate, ShoppingListItem as ShoppingListSchema
from src.backend.services.shopping_list_service import ShoppingListService

router = APIRouter()
shopping_list_service = ShoppingListService()

@router.post("/", response_model=ShoppingListSchema, status_code=status.HTTP_201_CREATED)
def create_shopping_item(item: ShoppingListCreate, db: Session = Depends(get_db)):
    return shopping_list_service.create(db, item)

@router.get("/", response_model=list[ShoppingListSchema])
def list_shopping_items(user_id: int, db: Session = Depends(get_db)):
    return shopping_list_service.get_by_user(db, user_id)

@router.patch("/{item_id}/purchase")
def toggle_purchase(item_id: int, db: Session = Depends(get_db)):
    return shopping_list_service.toggle_purchase(db, item_id)

@router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_shopping_item(item_id: int, db: Session = Depends(get_db)):
    shopping_list_service.delete(db, item_id)
    return None
