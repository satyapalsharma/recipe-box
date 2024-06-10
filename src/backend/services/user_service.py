from sqlalchemy.orm import Session
from sqlalchemy import func
from src.backend.models.user import User
from src.backend.models.recipe import Recipe
from src.backend.schemas.user import UserUpdate
from src.backend.schemas.profile import ProfileUpdate
from src.backend.utils.errors import NotFoundException

class UserService:
    def get_by_id(self, db: Session, user_id: int):
        user = db.query(User).filter(User.id == user_id).first()
        if not user:
            raise NotFoundException("User")
        return user
    
    def update(self, db: Session, user_id: int, user_update: UserUpdate):
        user = self.get_by_id(db, user_id)
        update_data = user_update.model_dump(exclude_unset=True)
        for field, value in update_data.items():
            setattr(user, field, value)
        db.commit()
        db.refresh(user)
        return user
    
    def delete(self, db: Session, user_id: int):
        user = self.get_by_id(db, user_id)
        db.delete(user)
        db.commit()

    def get_profile(self, db: Session, user_id: int, skip: int = 0, limit: int = 20):
        user = self.get_by_id(db, user_id)
        
        recipes_query = db.query(Recipe).filter(Recipe.user_id == user_id)
        recipe_count = recipes_query.count()
        recipes = recipes_query.offset(skip).limit(limit).all()
        
        return {
            "username": user.username,
            "bio": user.bio,
            "avatar_url": user.avatar_url,
            "recipe_count": recipe_count,
            "recipes": recipes
        }

    def update_profile(self, db: Session, user_id: int, profile_update: ProfileUpdate):
        user = self.get_by_id(db, user_id)
        update_data = profile_update.model_dump(exclude_unset=True)
        for field, value in update_data.items():
            setattr(user, field, value)
        db.commit()
        db.refresh(user)
        return user
