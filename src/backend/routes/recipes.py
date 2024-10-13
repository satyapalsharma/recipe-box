from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session, selectinload
from sqlalchemy import func
from typing import List
from ..database import get_db
from ..models.recipe import Recipe as RecipeModel
from ..models.comment import Comment as CommentModel
from ..schemas.recipe import RecipeCreate, RecipeUpdate, Recipe as RecipeSchema

router = APIRouter()


@router.post("/", response_model=RecipeSchema)
def create_recipe(recipe: RecipeCreate, db: Session = Depends(get_db)):
    db_recipe = RecipeModel(**recipe.dict())
    db.add(db_recipe)
    db.commit()
    db.refresh(db_recipe)
    return db_recipe


@router.get("/", response_model=List[RecipeSchema])
def list_recipes(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    recipes = (
        db.query(RecipeModel, func.count(CommentModel.id).label("comment_count"))
        .outerjoin(CommentModel, CommentModel.recipe_id == RecipeModel.id)
        .group_by(RecipeModel.id)
        .offset(skip)
        .limit(limit)
        .all()
    )
    result = []
    for recipe, count in recipes:
        recipe.comment_count = count
        result.append(recipe)
    return result


@router.get("/{recipe_id}", response_model=RecipeSchema)
def get_recipe(recipe_id: int, db: Session = Depends(get_db)):
    recipe = (
        db.query(RecipeModel)
        .options(selectinload(RecipeModel.comments))
        .filter(RecipeModel.id == recipe_id)
        .first()
    )
    if not recipe:
        raise HTTPException(status_code=404, detail="Recipe not found")
    recipe.comments.sort(key=lambda c: c.created_at)
    recipe.comment_count = len(recipe.comments)
    return recipe


@router.put("/{recipe_id}", response_model=RecipeSchema)
def update_recipe(recipe_id: int, recipe: RecipeUpdate, db: Session = Depends(get_db)):
    db_recipe = db.query(RecipeModel).filter(RecipeModel.id == recipe_id).first()
    if not db_recipe:
        raise HTTPException(status_code=404, detail="Recipe not found")
    for key, value in recipe.dict(exclude_unset=True).items():
        setattr(db_recipe, key, value)
    db.commit()
    db.refresh(db_recipe)
    return db_recipe


@router.delete("/{recipe_id}")
def delete_recipe(recipe_id: int, db: Session = Depends(get_db)):
    db_recipe = db.query(RecipeModel).filter(RecipeModel.id == recipe_id).first()
    if not db_recipe:
        raise HTTPException(status_code=404, detail="Recipe not found")
    db.delete(db_recipe)
    db.commit()
    return {"message": "Recipe deleted successfully"}


@router.get("/search/ingredient")
def search_by_ingredient(ingredient: str = Query(...), db: Session = Depends(get_db)):
    recipes = db.query(RecipeModel).filter(RecipeModel.title.contains(ingredient)).all()
    return recipes
