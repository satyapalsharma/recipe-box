import uuid
from sqlalchemy.orm import Session
from src.backend.models.recipe import Recipe, recipe_categories, recipe_tags
from src.backend.models.category import Category
from src.backend.models.tag import Tag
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

        # Associate categories
        if recipe.category_ids:
            from src.backend.models.category import Category
            categories = db.query(Category).filter(Category.id.in_(recipe.category_ids)).all()
            db_recipe.categories = categories

        # Associate tags
        if recipe.tag_ids:
            from src.backend.models.tag import Tag
            tags = db.query(Tag).filter(Tag.id.in_(recipe.tag_ids)).all()
            db_recipe.tags = tags

        db.commit()
        db.refresh(db_recipe)
        return db_recipe

    def get_all(self, db: Session, skip: int = 0, limit: int = 100,
                category: str | None = None, tag: str | None = None):
        query = db.query(Recipe)

        if category:
            query = query.join(
                recipe_categories, Recipe.id == recipe_categories.c.recipe_id
            ).join(Category, Category.id == recipe_categories.c.category_id).filter(
                Category.name.ilike(f"%{category}%")
            )

        if tag:
            query = query.join(
                recipe_tags, Recipe.id == recipe_tags.c.recipe_id
            ).join(Tag, Tag.id == recipe_tags.c.tag_id).filter(
                Tag.name.ilike(f"%{tag}%")
            )

        return query.distinct().offset(skip).limit(limit).all()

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
            if field in ("category_ids", "tag_ids"):
                continue
            setattr(db_recipe, field, value)

        if hasattr(recipe, "category_ids") and recipe.category_ids is not None:
            categories = db.query(Category).filter(Category.id.in_(recipe.category_ids)).all()
            db_recipe.categories = categories

        if hasattr(recipe, "tag_ids") and recipe.tag_ids is not None:
            tags = db.query(Tag).filter(Tag.id.in_(recipe.tag_ids)).all()
            db_recipe.tags = tags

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
