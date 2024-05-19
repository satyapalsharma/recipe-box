from sqlalchemy.orm import Session
from src.backend.models.rating import Rating
from src.backend.schemas.rating import RatingCreate
from src.backend.utils.errors import NotFoundException

class RatingService:
    def create(self, db: Session, rating: RatingCreate):
        db_rating = Rating(
            value=rating.value,
            recipe_id=rating.recipe_id,
            user_id=1  # TODO: Get from current user
        )
        db.add(db_rating)
        db.commit()
        db.refresh(db_rating)
        return db_rating
    
    def get_by_recipe(self, db: Session, recipe_id: int):
        return db.query(Rating).filter(Rating.recipe_id == recipe_id).all()
    
    def update(self, db: Session, rating_id: int, rating: RatingCreate):
        db_rating = db.query(Rating).filter(Rating.id == rating_id).first()
        if not db_rating:
            raise NotFoundException("Rating")
        db_rating.value = rating.value
        db.commit()
        db.refresh(db_rating)
        return db_rating
    
    def delete(self, db: Session, rating_id: int):
        rating = db.query(Rating).filter(Rating.id == rating_id).first()
        if not rating:
            raise NotFoundException("Rating")
        db.delete(rating)
        db.commit()
