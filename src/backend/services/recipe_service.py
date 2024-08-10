from sqlalchemy.orm import Session
from src.backend.models.recipe import Recipe
from src.backend.schemas.recipe import RecipeCreate, RecipeUpdate
from src.backend.utils.errors import NotFoundException, ForbiddenException

class RecipeService:
    def create(self, db: Session, recipe: RecipeCreate, user_id: int):
        db_recipe = Recipe(
            title=recipe.title,
            description=recipe.description,
            instructions=recipe.instructions,
            prep_time=recipe.prep_time,
            cook_time=recipe.cook_time,
            cooking_time_minutes=recipe.cooking_time_minutes,
            servings=recipe.servings,
            difficulty=recipe.difficulty,
            ingredients=recipe.ingredients,
            image_url=recipe.image_url,
            source_url=recipe.source_url,
            user_id=user_id
        )
        db.add(db_recipe)
        db.commit()
        db.refresh(db_recipe)
        return db_recipe
    
    def get_all(self, db: Session, page: int = 1, limit: int = 100):
        skip = (page - 1) * limit
        return db.query(Recipe).order_by(Recipe.created_at.desc()).offset(skip).limit(limit).all()
    
    def get_by_id(self, db: Session, recipe_id: int):
        recipe = db.query(Recipe).filter(Recipe.id == recipe_id).first()
        if not recipe:
            raise NotFoundException("Recipe")
        return recipe
    
    def update(self, db: Session, recipe_id: int, recipe: RecipeUpdate, user_id: int):
        db_recipe = self.get_by_id(db, recipe_id)
        if db_recipe.user_id != user_id:
            raise ForbiddenException()
        update_data = recipe.model_dump(exclude_unset=True)
        for field, value in update_data.items():
            setattr(db_recipe, field, value)
        db.commit()
        db.refresh(db_recipe)
        return db_recipe
    
    def delete(self, db: Session, recipe_id: int, user_id: int):
        recipe = self.get_by_id(db, recipe_id)
        if recipe.user_id != user_id:
            raise ForbiddenException()
        db.delete(recipe)
        db.commit()
    
    def search_by_ingredient(self, db: Session, ingredient: str):
        # Stub implementation
        return []
