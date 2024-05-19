from sqlalchemy.orm import Session
from src.backend.models.category import Category
from src.backend.schemas.category import CategoryCreate
from src.backend.utils.errors import NotFoundException

class CategoryService:
    def create(self, db: Session, category: CategoryCreate):
        db_category = Category(
            name=category.name,
            description=category.description
        )
        db.add(db_category)
        db.commit()
        db.refresh(db_category)
        return db_category
    
    def get_all(self, db: Session):
        return db.query(Category).all()
    
    def get_by_id(self, db: Session, category_id: int):
        category = db.query(Category).filter(Category.id == category_id).first()
        if not category:
            raise NotFoundException("Category")
        return category
