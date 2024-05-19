from sqlalchemy.orm import Session
from src.backend.models.comment import Comment
from src.backend.schemas.comment import CommentCreate
from src.backend.utils.errors import NotFoundException

class CommentService:
    def create(self, db: Session, comment: CommentCreate):
        db_comment = Comment(
            content=comment.content,
            recipe_id=comment.recipe_id,
            user_id=1  # TODO: Get from current user
        )
        db.add(db_comment)
        db.commit()
        db.refresh(db_comment)
        return db_comment
    
    def get_by_recipe(self, db: Session, recipe_id: int):
        return db.query(Comment).filter(Comment.recipe_id == recipe_id).all()
    
    def delete(self, db: Session, comment_id: int):
        comment = db.query(Comment).filter(Comment.id == comment_id).first()
        if not comment:
            raise NotFoundException("Comment")
        db.delete(comment)
        db.commit()
