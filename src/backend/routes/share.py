from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from src.backend.database import get_db
from src.backend.schemas.recipe import Recipe as RecipeSchema
from src.backend.services.recipe_service import RecipeService
from src.backend.utils.errors import NotFoundException

router = APIRouter()
recipe_service = RecipeService()

@router.get("/{token}", response_model=RecipeSchema)
def get_recipe_by_share_token(token: str, db: Session = Depends(get_db)):
    """
    Public endpoint to retrieve a recipe by its share token.
    No authentication required.
    """
    try:
        recipe = recipe_service.get_by_share_token(db, token)
        return recipe
    except NotFoundException:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Recipe not found"
        )
