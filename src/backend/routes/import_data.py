from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from src.backend.database import get_db
from src.backend.schemas.recipe import RecipeCreate
from src.backend.services.import_service import ImportService

router = APIRouter()
import_service = ImportService()

@router.post("/url")
def import_from_url(url: str, db: Session = Depends(get_db)):
    return import_service.import_from_url(db, url)
