from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from src.backend.database import get_db
from src.backend.schemas.recipe import RecipeCreate, Recipe as RecipeSchema
from src.backend.schemas.rating import RatingCreate, Rating as RatingSchema
from src.backend.services.recipe_service import RecipeService
from src.backend.services.rating_service import RatingService
from src.backend.routes.auth import oauth2_scheme, get_current_user
from src.backend.utils.errors import UnauthorizedException

router = APIRouter()
recipe_service = RecipeService()
rating_service = RatingService()

@router.post("/", response_model=RecipeSchema, status_code=status.HTTP_201_CREATED)
def create_recipe(recipe: RecipeCreate, db: Session = Depends(get_db)):
    return recipe_service.create(db, recipe)

@router.get("/", response_model=list[RecipeSchema])
def list_recipes(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return recipe_service.get_all(db, skip, limit)

@router.get("/{recipe_id}", response_model=RecipeSchema)
def get_recipe(recipe_id: int, db: Session = Depends(get_db)):
    return recipe_service.get_by_id(db, recipe_id)

@router.put("/{recipe_id}", response_model=RecipeSchema)
def update_recipe(recipe_id: int, recipe: RecipeCreate, db: Session = Depends(get_db)):
    return recipe_service.update(db, recipe_id, recipe)

@router.delete("/{recipe_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_recipe(recipe_id: int, db: Session = Depends(get_db)):
    recipe_service.delete(db, recipe_id)
    return None

@router.get("/search/ingredient")
def search_by_ingredient(ingredient: str = Query(...), db: Session = Depends(get_db)):
    return recipe_service.search_by_ingredient(db, ingredient)

@router.post("/{recipe_id}/rate", response_model=RatingSchema, status_code=status.HTTP_201_CREATED)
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

@router.get("/{recipe_id}/rating", response_model=RatingSchema)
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
