from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from src.backend.database import get_db
from src.backend.schemas.meal_plan import MealPlanCreate, MealPlan as MealPlanSchema
from src.backend.services.meal_plan_service import MealPlanService

router = APIRouter()
meal_plan_service = MealPlanService()

@router.post("/", response_model=MealPlanSchema, status_code=status.HTTP_201_CREATED)
def create_meal_plan(meal_plan: MealPlanCreate, db: Session = Depends(get_db)):
    return meal_plan_service.create(db, meal_plan)

@router.get("/", response_model=list[MealPlanSchema])
def list_meal_plans(user_id: int, db: Session = Depends(get_db)):
    return meal_plan_service.get_by_user(db, user_id)

@router.delete("/{meal_plan_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_meal_plan(meal_plan_id: int, db: Session = Depends(get_db)):
    meal_plan_service.delete(db, meal_plan_id)
    return None
