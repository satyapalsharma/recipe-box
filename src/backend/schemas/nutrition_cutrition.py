from pydantic import BaseModel
from typing import List, Optional


class NutritionResponse(BaseModel):
    calories: float
    protein_g: float
    fat_g: float
    carbs_g: float
    warnings: List[str] = []
    total_calories: float
    total_protein_g: float
    total_fat_g: float
    total_carbs_g: float
    servings: int
    ingredient_count: int
    matched_ingredients: int
