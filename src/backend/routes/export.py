from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from src.backend.database import get_db
from src.backend.services.export_service import ExportService

router = APIRouter()
export_service = ExportService()

@router.get("/recipe/{recipe_id}/pdf")
def export_recipe_pdf(recipe_id: int, db: Session = Depends(get_db)):
    return export_service.export_pdf(db, recipe_id)
