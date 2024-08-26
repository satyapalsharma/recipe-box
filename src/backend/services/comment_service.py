from sqlalchemy.orm import Session
from src.backend.models.comment import Comment
from src.backend.schemas.comment import CommentCreate, CommentUpdate
from src.backend.utils.errors import NotFoundException


class CommentService:
    def create(self, db: Session, comment: CommentCreate, user_id: int, recipe_id: int) -> Comment:
        db_comment = Comment(
            content=comment.content,
            recipe_id=recipe_id,
            user_id=user_id,
        )
        db.add(db_comment)
        db.commit()
        db.refresh(db_comment)
        return db_comment

    def get_by_recipe(self, db: Session, recipe_id: int) -> list[Comment]:
        return (
            db.query(Comment)
            .filter(Comment.recipe_id == recipe_id)
            .order_by(Comment.created_at.asc())
            .all()
        )

    def get_by_id(self, db: Session, comment_id: int) -> Comment | None:
        return db.query(Comment).filter(Comment.id == comment_id).first()

    def update(self, db: Session, comment: Comment, comment_update: CommentUpdate) -> Comment:
        comment.content = comment_update.content
        db.commit()
        db.refresh(comment)
        return comment

    def delete(self, db: Session, comment: Comment) -> None:
        db.delete(comment)
        db.commit()
