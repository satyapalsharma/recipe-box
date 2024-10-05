from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session, selectinload
from sqlalchemy import func, select
from typing import List
from ..database import get_db
from ..models.recipe import Recipe
from ..models.comment import Comment
from ..schemas.recipe import RecipeCreate, RecipeUpdate, Recipe

router = APIRouter()


@router.post("/", response_model=Recipe)
def create_recipe(recipe: RecipeCreate, db: Session = Depends(get_db)):
    db_recipe = Recipe(**recipe.dict())
    db.add(db_recipe)
    db.commit()
    db.refresh(db_recipe)
    return db_recipe


@router.get("/", response_model=List[Recipe])
def list_recipes(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    comment_count_subquery = (
        select(func.count(Comment.id))
        .where(Comment.recipe_id == Recipe.id)
        .correlate(Recipe)
        .scalar_subquery()
    )
    recipes = (
        db.query(Recipe, comment_count_subquery.label("comment_count"))
        .outerjoin(Comment)
        .group_by(Recipe.id)
        .offset(skip)
        .limit(limit)
        .all()
    )
    result = []
    for recipe, count in recipes:
        recipe.comment_count = count
        result.append(recipe)
    return result


@router.get("/{recipe_id}", response_model=Recipe)
def get_recipe(recipe_id: int, db: Session = Depends(get_db)):
    recipe = (
        db.query(Recipe)
        .options(selectinload(Recipe.comments))
        .filter(Recipe.id == recipe_id)
        .first()
    )
    if not recipe:
        raise HTTPException(status_code=404, detail="Recipe not found")
    recipe.comments.sort(key=lambda c: c.created_at)
    recipe.comment_count = len(recipe.comments)
    return recipe


@router.put("/{recipe_id}", response_model=Recipe)
def update_recipe(recipe_id: int, recipe: RecipeUpdate, db: Session = Depends(get_db)):
    db_recipe = db.query(Recipe).filter(Recipe.id == recipe_id).first()
    if not db_recipe:
        raise HTTPException(status_code=404, detail="Recipe not found")
    for key, value in recipe.dict(exclude_unset=True).items():
        setattr(db_recipe, key, value)
    db.commit()
    db.refresh(db_recipe)
    return db_recipe


@router.delete("/{recipe_id}")
def delete_recipe(recipe_id: int, db: Session = Depends(get_db)):
    db_recipe = db.query(Recipe).filter(Recipe.id == recipe_id).first()
    if not db_recipe:
        raise HTTPException(status_code=404, detail="Recipe not found")
    db.delete(db_recipe)
    db.commit()
    return {"message": "Recipe deleted successfully"}


@router.get("/search/ingredient")
def search_by_ingredient(ingredient: str = Query(...), db: Session = Depends(get_db)):
    recipes = db.query(Recipe).filter(Recipe.title.contains(ingredient)).all()
    return recipes
