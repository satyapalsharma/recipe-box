from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from src.backend.database import get_db
from src.backend.schemas.recipe import Recipe as RecipeSchema
from src.backend.services.favorite_service import FavoriteService
from src.backend.services.auth_service import AuthService
from src.backend.routes.auth import oauth2_scheme
from src.backend.utils.errors import NotFoundException

router = APIRouter()
favorite_service = FavoriteService()
auth_service = AuthService()

@router.post("/recipes/{recipe_id}/favorite", status_code=status.HTTP_200_OK)
def favorite_recipe(
    recipe_id: int,
    db: Session = Depends(get_db),
    token: str = Depends(oauth2_scheme)
):
    try:
        current_user = auth_service.get_current_user(db, token)
    except Exception:
        raise HTTPException(status_code=401, detail="Invalid authentication credentials")

    try:
        favorite = favorite_service.create(db, current_user.id, recipe_id)
        return {"message": "Recipe favorited successfully", "favorite_id": favorite.id}
    except NotFoundException:
        raise HTTPException(status_code=404, detail="Recipe not found")

@router.delete("/recipes/{recipe_id}/favorite", status_code=status.HTTP_204_NO_CONTENT)
def unfavorite_recipe(
    recipe_id: int,
    db: Session = Depends(get_db),
    token: str = Depends(oauth2_scheme)
):
    try:
        current_user = auth_service.get_current_user(db, token)
    except Exception:
        raise HTTPException(status_code=401, detail="Invalid authentication credentials")

    try:
        favorite_service.delete(db, current_user.id, recipe_id)
    except NotFoundException:
        raise HTTPException(status_code=404, detail="Favorite not found")
    return None

@router.get("/users/me/favorites", response_model=list[RecipeSchema])
def get_my_favorites(
    db: Session = Depends(get_db),
    token: str = Depends(oauth2_scheme)
):
    try:
        current_user = auth_service.get_current_user(db, token)
    except Exception:
        raise HTTPException(status_code=401, detail="Invalid authentication credentials")

    recipes = favorite_service.get_user_favorites(db, current_user.id)
    return recipes
