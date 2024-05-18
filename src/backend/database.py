from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, Session
from src.backend.config import settings
from src.backend.utils.logger import logger

engine = create_engine(settings.DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

def get_db() -> Session:
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def init_db():
    from src.backend.models import user, recipe, comment, rating, category, tag, meal_plan, shopping_list, nutritional_info
    Base.metadata.create_all(bind=engine)
    logger.info("Database initialized")
