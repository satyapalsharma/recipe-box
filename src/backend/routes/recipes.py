from fastapi import APIRouter, Depends, HTTPException, status, Query
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session
from src.backend.database import get_db
from src.backend.schemas.recipe import RecipeCreate, RecipeUpdate, Recipe as RecipeSchema
from src.backend.services.recipe_service import RecipeService
from src.backend.routes.auth import get_current_user
from src.backend.utils.errors import RecipeBoxException

router = APIRouter()
recipe_service = RecipeService()

@router.post("/", response_model=RecipeSchema, status_code=status.HTTP_201_CREATED)
def create_recipe(
    recipe: RecipeCreate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    try:
        return recipe_service.create(db, recipe, current_user.id)
    except RecipeBoxException as e:
        raise HTTPException(status_code=e.status_code, detail=e.message)

@router.get("/", response_model=list[RecipeSchema])
def list_recipes(
    page: int = Query(1, ge=1),
    limit: int = Query(100, ge=1, le=100),
    db: Session = Depends(get_db)
):
    return recipe_service.get_all(db, page, limit)

@router.get("/{recipe_id}", response_model=RecipeSchema)
def get_recipe(recipe_id: int, db: Session = Depends(get_db)):
    try:
        return recipe_service.get_by_id(db, recipe_id)
    except RecipeBoxException as e:
        raise HTTPException(status_code=e.status_code, detail=e.message)

@router.put("/{recipe_id}", response_model=RecipeSchema)
def update_recipe(
    recipe_id: int,
    recipe: RecipeUpdate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    try:
        return recipe_service.update(db, recipe_id, recipe, current_user.id)
    except RecipeBoxException as e:
        raise HTTPException(status_code=e.status_code, detail=e.message)

@router.delete("/{recipe_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_recipe(
    recipe_id: int,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    try:
        recipe_service.delete(db, recipe_id, current_user.id)
    except RecipeBoxException as e:
        raise HTTPException(status_code=e.status_code, detail=e.message)
    return None

@router.get("/search/ingredient")
def search_by_ingredient(
    q: str = Query("", description="Comma-separated ingredient search terms"),
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=1000),
    db: Session = Depends(get_db)
):
    return recipe_service.search_by_ingredient(db, q, skip, limit)
