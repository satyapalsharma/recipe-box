from sqlalchemy.orm import Session
from src.backend.models.tag import Tag
from src.backend.schemas.tag import TagCreate
from src.backend.utils.errors import NotFoundException

class TagService:
    def create(self, db: Session, tag: TagCreate):
        db_tag = Tag(name=tag.name)
        db.add(db_tag)
        db.commit()
        db.refresh(db_tag)
        return db_tag
    
    def get_all(self, db: Session):
        return db.query(Tag).all()
    
    def get_by_id(self, db: Session, tag_id: int):
        tag = db.query(Tag).filter(Tag.id == tag_id).first()
        if not tag:
            raise NotFoundException("Tag")
        return tag
