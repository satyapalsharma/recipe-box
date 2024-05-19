from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from src.backend.database import get_db
from src.backend.schemas.tag import TagCreate, Tag as TagSchema
from src.backend.services.tag_service import TagService

router = APIRouter()
tag_service = TagService()

@router.post("/", response_model=TagSchema, status_code=status.HTTP_201_CREATED)
def create_tag(tag: TagCreate, db: Session = Depends(get_db)):
    return tag_service.create(db, tag)

@router.get("/", response_model=list[TagSchema])
def list_tags(db: Session = Depends(get_db)):
    return tag_service.get_all(db)

@router.get("/{tag_id}", response_model=TagSchema)
def get_tag(tag_id: int, db: Session = Depends(get_db)):
    return tag_service.get_by_id(db, tag_id)
