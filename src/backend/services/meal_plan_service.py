from sqlalchemy.orm import Session
from src.backend.models.meal_plan import MealPlan
from src.backend.schemas.meal_plan import MealPlanCreate
from src.backend.utils.errors import NotFoundException

class MealPlanService:
    def create(self, db: Session, meal_plan: MealPlanCreate):
        db_meal_plan = MealPlan(
            date=meal_plan.date,
            meal_type=meal_plan.meal_type,
            recipe_id=meal_plan.recipe_id,
            user_id=1  # TODO: Get from current user
        )
        db.add(db_meal_plan)
        db.commit()
        db.refresh(db_meal_plan)
        return db_meal_plan
    
    def get_by_user(self, db: Session, user_id: int):
        return db.query(MealPlan).filter(MealPlan.user_id == user_id).all()
    
    def delete(self, db: Session, meal_plan_id: int):
        meal_plan = db.query(MealPlan).filter(MealPlan.id == meal_plan_id).first()
        if not meal_plan:
            raise NotFoundException("Meal plan")
        db.delete(meal_plan)
        db.commit()
