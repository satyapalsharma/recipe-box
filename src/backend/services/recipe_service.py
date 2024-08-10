from sqlalchemy.orm import Session
from sqlalchemy import select, func, desc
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
            ingredients=recipe.ingredients or [],
            user_id=1  # TODO: Get from current user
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
    
    def search_by_ingredient(self, db: Session, query: str, skip: int = 0, limit: int = 100):
        terms = [t.strip() for t in query.split(',') if t.strip()]
        
        if not terms:
            return db.query(Recipe).order_by(Recipe.created_at.desc()).offset(skip).limit(limit).all()
        
        # Build EXISTS conditions for each search term
        match_conditions = []
        for term in terms:
            ingredient_tvf = func.jsonb_array_elements_text(Recipe.ingredients).table_valued('ingredient')
            condition = func.exists(
                select(1).select_from(ingredient_tvf).where(
                    ingredient_tvf.c.ingredient.ilike(f'%{term}%')
                )
            )
            match_conditions.append(condition)
        
        # Build match count expression: sum of 1 for each matched term
        match_count = func.coalesce(
            func.sum(
                func.case(
                    *[(c, 1) for c in match_conditions],
                    else_=0
                )
            ),
            0
        ).label('match_count')
        
        # Build and execute query
        stmt = (
            select(Recipe, match_count)
            .where(match_count > 0)
            .group_by(Recipe.id)
            .order_by(desc('match_count'), desc(Recipe.created_at))
            .offset(skip)
            .limit(limit)
        )
        
        results = db.execute(stmt).all()
        return [row[0] for row in results]
