from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from ..database import get_db
from ..schemas.recipe import RecipeCreate, RecipeUpdate, Recipe
from ..models.recipe import Recipe as RecipeModel
from ..models.category import Category
from ..models.tag import Tag

router = APIRouter()


@router.post("/", response_model=Recipe, status_code=status.HTTP_201_CREATED)
def create_recipe(recipe: RecipeCreate, db: Session = Depends(get_db)):
    # Validate category_ids
    categories = []
    if recipe.category_ids:
        categories = db.query(Category).filter(Category.id.in_(recipe.category_ids)).all()
        if len(categories) != len(recipe.category_ids):
            raise HTTPException(status_code=400, detail="Invalid category_id")

    # Validate tag_ids
    tags = []
    if recipe.tag_ids:
        tags = db.query(Tag).filter(Tag.id.in_(recipe.tag_ids)).all()
        if len(tags) != len(recipe.tag_ids):
            raise HTTPException(status_code=400, detail="Invalid tag_id")

    # Create recipe
    recipe_data = recipe.model_dump(exclude={"category_ids", "tag_ids"})
    db_recipe = RecipeModel(**recipe_data)
    db_recipe.categories = categories
    db_recipe.tags = tags

    db.add(db_recipe)
    db.commit()
    db.refresh(db_recipe)
    return db_recipe


@router.get("/", response_model=List[Recipe])
def list_recipes(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    recipes = db.query(RecipeModel).offset(skip).limit(limit).all()
    return recipes


@router.get("/{recipe_id}", response_model=Recipe)
def get_recipe(recipe_id: int, db: Session = Depends(get_db)):
    recipe = db.query(RecipeModel).filter(RecipeModel.id == recipe_id).first()
    if not recipe:
        raise HTTPException(status_code=404, detail="Recipe not found")
    return recipe


@router.get("/{recipe_id}/nutrition")
def get_recipe_nutrition(recipe_id: int, db: Session = Depends(get_db)):
    recipe = db.query(RecipeModel).filter(RecipeModel.id == recipe_id).first()
    if not recipe:
        raise HTTPException(status_code=404, detail="Recipe not found")
    if not recipe.nutritional_info:
        raise HTTPException(status_code=404, detail="Nutritional info not found")
    return recipe.nutritional_info


@router.put("/{recipe_id}", response_model=Recipe)
def update_recipe(recipe_id: int, recipe: RecipeUpdate, db: Session = Depends(get_db)):
    db_recipe = db.query(RecipeModel).filter(RecipeModel.id == recipe_id).first()
    if not db_recipe:
        raise HTTPException(status_code=404, detail="Recipe not found")

    # Validate and update category_ids
    if recipe.category_ids:
        categories = db.query(Category).filter(Category.id.in_(recipe.category_ids)).all()
        if len(categories) != len(recipe.category_ids):
            raise HTTPException(status_code=400, detail="Invalid category_id")
        db_recipe.categories = categories

    # Validate and update tag_ids
    if recipe.tag_ids:
        tags = db.query(Tag).filter(Tag.id.in_(recipe.tag_ids)).all()
        if len(tags) != len(recipe.tag_ids):
            raise HTTPException(status_code=400, detail="Invalid tag_id")
        db_recipe.tags = tags

    # Update other fields
    update_data = recipe.model_dump(exclude={"category_ids", "tag_ids"})
    for key, value in update_data.items():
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
    recipes = db.query(RecipeModel).filter(RecipeModel.description.contains(ingredient)).all()
    return recipes
