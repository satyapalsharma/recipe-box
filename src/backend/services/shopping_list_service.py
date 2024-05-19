from sqlalchemy.orm import Session
from src.backend.models.shopping_list import ShoppingList
from src.backend.schemas.shopping_list import ShoppingListCreate
from src.backend.utils.errors import NotFoundException

class ShoppingListService:
    def create(self, db: Session, item: ShoppingListCreate):
        db_item = ShoppingList(
            name=item.name,
            quantity=item.quantity,
            unit=item.unit,
            recipe_id=item.recipe_id,
            user_id=1  # TODO: Get from current user
        )
        db.add(db_item)
        db.commit()
        db.refresh(db_item)
        return db_item
    
    def get_by_user(self, db: Session, user_id: int):
        return db.query(ShoppingList).filter(ShoppingList.user_id == user_id).all()
    
    def toggle_purchase(self, db: Session, item_id: int):
        item = db.query(ShoppingList).filter(ShoppingList.id == item_id).first()
        if not item:
            raise NotFoundException("Shopping list item")
        item.is_purchased = not item.is_purchased
        db.commit()
        db.refresh(item)
        return item
    
    def delete(self, db: Session, item_id: int):
        item = db.query(ShoppingList).filter(ShoppingList.id == item_id).first()
        if not item:
            raise NotFoundException("Shopping list item")
        db.delete(item)
        db.commit()
