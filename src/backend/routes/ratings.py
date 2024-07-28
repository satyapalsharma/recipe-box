from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from src.backend.database import get_db
from src.backend.schemas.rating import RatingCreate, Rating as RatingSchema
from src.backend.services.rating_service import RatingService

router = APIRouter()
rating_service = RatingService()

@router.post("/", response_model=RatingSchema, status_code=status.HTTP_201_CREATED)
def create_rating(rating: RatingCreate, db: Session = Depends(get_db)):
    return rating_service.create(db, rating)

@router.get("/recipe/{recipe_id}", response_model=list[RatingSchema])
def get_ratings_for_recipe(recipe_id: int, db: Session = Depends(get_db)):
    return rating_service.get_by_recipe(db, recipe_id)

@router.put("/{rating_id}", response_model=RatingSchema)
def update_rating(rating_id: int, rating: RatingCreate, db: Session = Depends(get_db)):
    return rating_service.update(db, rating_id, rating)

@router.delete("/{rating_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_rating(rating_id: int, db: Session = Depends(get_db)):
    rating_service.delete(db, rating_id)
    return None
