import uuid
from sqlalchemy.orm import Session
from src.backend.models.recipe import Recipe
from src.backend.schemas.recipe import RecipeCreate, RecipeUpdate
from src.backend.utils.errors import NotFoundException

class RecipeService:
    def create(self, db: Session, recipe: RecipeCreate):
        db_recipe = Recipe(
            title=recipe.title,
            description=recipe.description,
            instructions=recipe.instructions,
            prep_time=recipe.prep_time,
            cook_time=recipe.cook_time,
            servings=recipe.servings,
            difficulty=recipe.difficulty,
            image_url=recipe.image_url,
            source_url=recipe.source_url,
            user_id=1,  # TODO: Get from current user
            share_token=str(uuid.uuid4())
        )
        db.add(db_recipe)
        db.commit()
        db.refresh(db_recipe)
        return db_recipe
    
    def get_all(self, db: Session, skip: int = 0, limit: int = 100):
        return db.query(Recipe).offset(skip).limit(limit).all()
    
    def get_by_id(self, db: Session, recipe_id: int):
        recipe = db.query(Recipe).filter(Recipe.id == recipe_id).first()
        if not recipe:
            raise NotFoundException("Recipe")
        return recipe

    def get_by_share_token(self, db: Session, share_token: str):
        recipe = db.query(Recipe).filter(Recipe.share_token == share_token).first()
        if not recipe:
            raise NotFoundException("Recipe")
        return recipe
    
    def update(self, db: Session, recipe_id: int, recipe: RecipeUpdate):
        db_recipe = self.get_by_id(db, recipe_id)
        update_data = recipe.model_dump(exclude_unset=True)
        for field, value in update_data.items():
            setattr(db_recipe, field, value)
        db.commit()
        db.refresh(db_recipe)
        return db_recipe
    
    def delete(self, db: Session, recipe_id: int):
        recipe = self.get_by_id(db, recipe_id)
        db.delete(recipe)
        db.commit()
    
    def search_by_ingredient(self, db: Session, ingredient: str):
        # Stub implementation
        return []
