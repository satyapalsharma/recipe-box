from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from src.backend.database import get_db
from src.backend.schemas.rating import RatingCreate, Rating as RatingSchema
from src.backend.services.rating_service import RatingService
from src.backend.routes.auth import oauth2_scheme, get_current_user
from src.backend.utils.errors import UnauthorizedException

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

@router.post("/recipes/{recipe_id}/rate", response_model=RatingSchema, status_code=status.HTTP_201_CREATED)
def rate_recipe(
    recipe_id: int,
    rating_data: RatingCreate,
    db: Session = Depends(get_db),
    token: str = Depends(oauth2_scheme)
):
    try:
        current_user = get_current_user(db, token)
    except UnauthorizedException:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Not authenticated")
    
    return rating_service.create_or_update(
        db=db,
        user_id=current_user.id,
        recipe_id=recipe_id,
        rating_value=rating_data.value
    )

@router.get("/recipes/{recipe_id}/rating", response_model=RatingSchema)
def get_user_recipe_rating(
    recipe_id: int,
    db: Session = Depends(get_db),
    token: str = Depends(oauth2_scheme)
):
    try:
        current_user = get_current_user(db, token)
    except UnauthorizedException:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Not authenticated")
    
    rating = rating_service.get_user_rating(db, current_user.id, recipe_id)
    if not rating:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="No rating found for this recipe")
    return rating
