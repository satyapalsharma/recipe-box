from fastapi import APIRouter, Depends, HTTPException, status, File, UploadFile
from sqlalchemy.orm import Session
from src.backend.database import get_db
from src.backend.services.upload_service import UploadService

router = APIRouter()
upload_service = UploadService()

@router.post("/image")
def upload_image(file: UploadFile = File(...), db: Session = Depends(get_db)):
    return upload_service.upload_image(file)
