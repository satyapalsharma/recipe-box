from fastapi import APIRouter, Depends, HTTPException, status, Query
from fastapi.responses import Response
from sqlalchemy.orm import Session
from src.backend.database import get_db
from src.backend.schemas.recipe import RecipeCreate, Recipe as RecipeSchema
from src.backend.schemas.nutrition_cutrition import NutritionResponse
from src.backend.services.recipe_service import RecipeService
from src.backend.services.export_service import ExportService
from src.backend.services.nutrition_calculator import calculate_nutrition
from src.backend.utils.errors import NotFoundException

router = APIRouter()
recipe_service = RecipeService()
export_service = ExportService()

@router.post("/", response_model=RecipeSchema, status_code=status.HTTP_201_CREATED)
def create_recipe(recipe: RecipeCreate, db: Session = Depends(get_db)):
    return recipe_service.create(db, recipe)

@router.get("/", response_model=list[RecipeSchema])
def list_recipes(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return recipe_service.get_all(db, skip, limit)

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

@router.get("/search/ingredient")
def search_by_ingredient(ingredient: str = Query(...), db: Session = Depends(get_db)):
    return recipe_service.search_by_ingredient(db, ingredient)

@router.get("/{recipe_id}/export/pdf")
def export_recipe_pdf(recipe_id: int, db: Session = Depends(get_db)):
    try:
        recipe = recipe_service.get_by_id(db, recipe_id)
    except NotFoundException:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Recipe not found")
    
    pdf_bytes = export_service.export_pdf(db, recipe_id)
    
    return Response(
        content=pdf_bytes,
        media_type="application/pdf",
        headers={
            "Content-Disposition": f"attachment; filename=\"recipe_{recipe_id}.pdf\""
        }
    )
