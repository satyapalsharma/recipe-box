from sqlalchemy.orm import Session
from src.backend.models.nutritional_info import NutritionalInfo
from src.backend.schemas.nutritional_info import NutritionalInfoCreate, NutritionalInfoUpdate
from src.backend.utils.errors import NotFoundException

class NutritionService:
    def create(self, db: Session, info: NutritionalInfoCreate):
        db_info = NutritionalInfo(
            recipe_id=info.recipe_id,
            calories=info.calories,
            protein=info.protein,
            carbohydrates=info.carbohydrates,
            fat=info.fat,
            fiber=info.fiber,
            sugar=info.sugar,
            sodium=info.sodium
        )
        db.add(db_info)
        db.commit()
        db.refresh(db_info)
        return db_info
    
    def get_by_recipe(self, db: Session, recipe_id: int):
        info = db.query(NutritionalInfo).filter(NutritionalInfo.recipe_id == recipe_id).first()
        if not info:
            raise NotFoundException("Nutritional info")
        return info
    
    def update(self, db: Session, recipe_id: int, info: NutritionalInfoUpdate):
        db_info = self.get_by_recipe(db, recipe_id)
        update_data = info.model_dump(exclude_unset=True)
        for field, value in update_data.items():
            setattr(db_info, field, value)
        db.commit()
        db.refresh(db_info)
        return db_info
