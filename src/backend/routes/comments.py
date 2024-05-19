from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from src.backend.database import get_db
from src.backend.schemas.comment import CommentCreate, Comment as CommentSchema
from src.backend.services.comment_service import CommentService

router = APIRouter()
comment_service = CommentService()

@router.post("/", response_model=CommentSchema, status_code=status.HTTP_201_CREATED)
def create_comment(comment: CommentCreate, db: Session = Depends(get_db)):
    return comment_service.create(db, comment)

@router.get("/recipe/{recipe_id}", response_model=list[CommentSchema])
def get_comments_for_recipe(recipe_id: int, db: Session = Depends(get_db)):
    return comment_service.get_by_recipe(db, recipe_id)

@router.delete("/{comment_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_comment(comment_id: int, db: Session = Depends(get_db)):
    comment_service.delete(db, comment_id)
    return None
