from fastapi import APIRouter, Depends, HTTPException, status, Query, File, UploadFile
from sqlalchemy.orm import Session
from src.backend.database import get_db
from src.backend.schemas.recipe import RecipeCreate, Recipe as RecipeSchema
from src.backend.schemas.nutrition_cutrition import NutritionResponse
from src.backend.services.recipe_service import RecipeService
from src.backend.services.upload_service import UploadService
from src.backend.services.nutrition_calculator import calculate_nutrition

router = APIRouter()
recipe_service = RecipeService()
upload_service = UploadService()

@router.post("/", response_model=RecipeSchema, status_code=status.HTTP_201_CREATED)
def create_recipe(recipe: RecipeCreate, db: Session = Depends(get_db)):
    return recipe_service.create(db, recipe)

@router.get("/", response_model=list[RecipeSchema])
def list_recipes(
    skip: int = 0,
    limit: int = 100,
    category: str | None = Query(None, description="Filter by category name (case-insensitive, partial match)"),
    tag: str | None = Query(None, description="Filter by tag name (case-insensitive, partial match)"),
    db: Session = Depends(get_db)
):
    return recipe_service.get_all(db, skip, limit, category=category, tag=tag)

@router.get("/{recipe_id}", response_model=RecipeSchema)
def get_recipe(recipe_id: int, db: Session = Depends(get_db)):
    return recipe_service.get_by_id(db, recipe_id)

@router.get("/{recipe_id}/nutrition", response_model=NutritionResponse)
def get_recipe_nutrition(recipe_id: int, db: Session = Depends(get_db)):
    recipe = recipe_service.get_by_id(db, recipe_id)
    ingredients = recipe.ingredients or []
    servings = recipe.servings or 4
    
    nutrition = calculate_nutrition(ingredients, servings)
    
    # Count matched ingredients
    matched = len(ingredients) - len([w for w in nutrition["warnings"] if "Unknown ingredient" in w])
    
    return NutritionResponse(
        calories=nutrition["calories"],
        protein_g=nutrition["protein_g"],
        fat_g=nutrition["fat_g"],
        carbs_g=nutrition["carbs_g"],
        warnings=nutrition["warnings"],
        total_calories=nutrition["total_calories"],
        total_protein_g=nutrition["total_protein_g"],
        total_fat_g=nutrition["total_fat_g"],
        total_carbs_g=nutrition["total_carbs_g"],
        servings=servings,
        ingredient_count=len(ingredients),
        matched_ingredients=matched,
    )

@router.put("/{recipe_id}", response_model=RecipeSchema)
def update_recipe(recipe_id: int, recipe: RecipeCreate, db: Session = Depends(get_db)):
    return recipe_service.update(db, recipe_id, recipe)

@router.delete("/{recipe_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_recipe(recipe_id: int, db: Session = Depends(get_db)):
    recipe_service.delete(db, recipe_id)
    return None

@router.post("/{recipe_id}/image")
def upload_recipe_image(recipe_id: int, file: UploadFile = File(...), db: Session = Depends(get_db)):
    recipe = recipe_service.get_by_id(db, recipe_id)
    upload_result = upload_service.upload_recipe_image(file)
    recipe.image_url = upload_result["url"]
    db.commit()
    db.refresh(recipe)
    return {"image_url": recipe.image_url}

@router.get("/search/ingredient")
def search_by_ingredient(ingredient: str = Query(...), db: Session = Depends(get_db)):
    return recipe_service.search_by_ingredient(db, ingredient)
