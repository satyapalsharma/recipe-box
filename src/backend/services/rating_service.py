from sqlalchemy.orm import Session
from sqlalchemy import func
from src.backend.models.rating import Rating
from src.backend.models.recipe import Recipe
from src.backend.schemas.rating import RatingCreate
from src.backend.utils.errors import NotFoundException, ValidationException

class RatingService:
    def create(self, db: Session, rating: RatingCreate):
        db_rating = Rating(
            value=rating.value,
            recipe_id=rating.recipe_id,
            user_id=1  # Default user for backward compatibility
        )
        db.add(db_rating)
        db.commit()
        db.refresh(db_rating)
        
        # Recalculate recipe average rating and count
        self.recalculate_recipe_rating(db, rating.recipe_id)
        
        return db_rating
    
    def create_or_update(self, db: Session, user_id: int, recipe_id: int, rating_value: int):
        # Validate rating value
        if rating_value < 1 or rating_value > 5:
            raise ValidationException("Rating must be between 1 and 5", status_code=400)
        
        # Check if recipe exists
        recipe = db.query(Recipe).filter(Recipe.id == recipe_id).first()
        if not recipe:
            raise NotFoundException("Recipe")
        
        # Check if user already rated this recipe
        existing_rating = db.query(Rating).filter(
            Rating.user_id == user_id,
            Rating.recipe_id == recipe_id
        ).first()
        
        if existing_rating:
            # Update existing rating
            existing_rating.value = rating_value
            db.commit()
            db.refresh(existing_rating)
        else:
            # Create new rating
            db_rating = Rating(
                value=rating_value,
                recipe_id=recipe_id,
                user_id=user_id
            )
            db.add(db_rating)
            db.commit()
            db.refresh(db_rating)
            existing_rating = db_rating
        
        # Recalculate recipe average rating and count
        self.recalculate_recipe_rating(db, recipe_id)
        
        return existing_rating
    
    def get_user_rating(self, db: Session, user_id: int, recipe_id: int):
        return db.query(Rating).filter(
            Rating.user_id == user_id,
            Rating.recipe_id == recipe_id
        ).first()
    
    def get_by_recipe(self, db: Session, recipe_id: int):
        return db.query(Rating).filter(Rating.recipe_id == recipe_id).all()
    
    def recalculate_recipe_rating(self, db: Session, recipe_id: int):
        result = db.query(
            func.avg(Rating.value).label("avg_rating"),
            func.count(Rating.id).label("count")
        ).filter(Rating.recipe_id == recipe_id).first()
        
        avg_rating = round(result.avg_rating, 1) if result.avg_rating is not None else None
        count = result.count if result.count is not None else 0
        
        recipe = db.query(Recipe).filter(Recipe.id == recipe_id).first()
        if recipe:
            recipe.average_rating = avg_rating
            recipe.rating_count = count
            db.commit()
            db.refresh(recipe)
    
    def update(self, db: Session, rating_id: int, rating: RatingCreate):
        db_rating = db.query(Rating).filter(Rating.id == rating_id).first()
        if not db_rating:
            raise NotFoundException("Rating")
        db_rating.value = rating.value
        db.commit()
        db.refresh(db_rating)
        
        # Recalculate recipe average rating and count
        self.recalculate_recipe_rating(db, db_rating.recipe_id)
        
        return db_rating
    
    def delete(self, db: Session, rating_id: int):
        rating = db.query(Rating).filter(Rating.id == rating_id).first()
        if not rating:
            raise NotFoundException("Rating")
        recipe_id = rating.recipe_id
        db.delete(rating)
        db.commit()
        
        # Recalculate recipe average rating and count
        self.recalculate_recipe_rating(db, recipe_id)
