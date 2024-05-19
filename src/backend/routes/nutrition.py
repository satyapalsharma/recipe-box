from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from src.backend.database import get_db
from src.backend.schemas.nutritional_info import NutritionalInfoCreate, NutritionalInfo as NutritionalInfoSchema
from src.backend.services.nutrition_service import NutritionService

router = APIRouter()
nutrition_service = NutritionService()

@router.post("/", response_model=NutritionalInfoSchema, status_code=status.HTTP_201_CREATED)
def create_nutritional_info(info: NutritionalInfoCreate, db: Session = Depends(get_db)):
    return nutrition_service.create(db, info)

@router.get("/recipe/{recipe_id}", response_model=NutritionalInfoSchema)
def get_nutritional_info(recipe_id: int, db: Session = Depends(get_db)):
    return nutrition_service.get_by_recipe(db, recipe_id)

@router.put("/recipe/{recipe_id}", response_model=NutritionalInfoSchema)
def update_nutritional_info(recipe_id: int, info: NutritionalInfoCreate, db: Session = Depends(get_db)):
    return nutrition_service.update(db, recipe_id, info)
