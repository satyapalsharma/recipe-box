from sqlalchemy.orm import Session
from src.backend.models.user import User
from src.backend.schemas.user import UserUpdate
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
