from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from src.backend.database import get_db
from src.backend.schemas.comment import CommentCreate, CommentUpdate, CommentResponse
from src.backend.services.comment_service import CommentService
from src.backend.services.recipe_service import RecipeService
from src.backend.utils.errors import NotFoundException
from src.backend.routes.auth import get_current_user

router = APIRouter()
comment_service = CommentService()
recipe_service = RecipeService()


@router.post("/recipes/{recipe_id}/comments", response_model=CommentResponse, status_code=status.HTTP_201_CREATED)
def create_comment(
    recipe_id: int,
    comment: CommentCreate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user),
):
    recipe = recipe_service.get_by_id(db, recipe_id)
    if not recipe:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Recipe not found")

    db_comment = comment_service.create(db, comment, user_id=current_user.id, recipe_id=recipe_id)
    return db_comment


@router.get("/recipes/{recipe_id}/comments", response_model=list[CommentResponse])
def get_comments_for_recipe(
    recipe_id: int,
    db: Session = Depends(get_db),
):
    recipe = recipe_service.get_by_id(db, recipe_id)
    if not recipe:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Recipe not found")

    return comment_service.get_by_recipe(db, recipe_id)


@router.put("/comments/{comment_id}", response_model=CommentResponse)
def update_comment(
    comment_id: int,
    comment_update: CommentUpdate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user),
):
    db_comment = comment_service.get_by_id(db, comment_id)
    if not db_comment:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Comment not found")

    if db_comment.user_id != current_user.id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Not authorized to edit this comment")

    return comment_service.update(db, db_comment, comment_update)


@router.delete("/comments/{comment_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_comment(
    comment_id: int,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user),
):
    db_comment = comment_service.get_by_id(db, comment_id)
    if not db_comment:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Comment not found")

    if db_comment.user_id != current_user.id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Not authorized to delete this comment")

    comment_service.delete(db, db_comment)
    return None
