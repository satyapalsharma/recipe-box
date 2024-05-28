from sqlalchemy.orm import Session
from src.backend.models.favorite import Favorite
from src.backend.models.recipe import Recipe
from src.backend.utils.errors import NotFoundException

class FavoriteService:
    def create(self, db: Session, user_id: int, recipe_id: int):
        # Check if recipe exists
        recipe = db.query(Recipe).filter(Recipe.id == recipe_id).first()
        if not recipe:
            raise NotFoundException("Recipe")

        # Check if already favorited (idempotent)
        existing = db.query(Favorite).filter(
            Favorite.user_id == user_id,
            Favorite.recipe_id == recipe_id
        ).first()
        if existing:
            return existing

        favorite = Favorite(user_id=user_id, recipe_id=recipe_id)
        db.add(favorite)
        db.commit()
        db.refresh(favorite)
        return favorite

    def delete(self, db: Session, user_id: int, recipe_id: int):
        favorite = db.query(Favorite).filter(
            Favorite.user_id == user_id,
            Favorite.recipe_id == recipe_id
        ).first()
        if not favorite:
            raise NotFoundException("Favorite")
        db.delete(favorite)
        db.commit()
        return None

    def get_user_favorites(self, db: Session, user_id: int):
        favorites = db.query(Favorite).filter(Favorite.user_id == user_id).all()
        return [fav.recipe for fav in favorites]
