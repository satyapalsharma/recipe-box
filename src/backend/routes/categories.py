from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from src.backend.database import get_db
from src.backend.schemas.category import CategoryCreate, Category as CategorySchema
from src.backend.services.category_service import CategoryService

router = APIRouter()
category_service = CategoryService()

@router.post("/", response_model=CategorySchema, status_code=status.HTTP_201_CREATED)
def create_category(category: CategoryCreate, db: Session = Depends(get_db)):
    return category_service.create(db, category)

@router.get("/", response_model=list[CategorySchema])
def list_categories(db: Session = Depends(get_db)):
    return category_service.get_all(db)

@router.get("/{category_id}", response_model=CategorySchema)
def get_category(category_id: int, db: Session = Depends(get_db)):
    return category_service.get_by_id(db, category_id)
