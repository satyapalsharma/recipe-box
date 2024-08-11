from sqlalchemy import Column, Integer, String, Text, Float, DateTime, ForeignKey, Boolean, Table, JSON
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from src.backend.database import Base

# Association tables
recipe_category = Table(
    'recipe_categories', Base.metadata,
    Column('recipe_id', Integer, ForeignKey('recipes.id'), primary_key=True),
    Column('category_id', Integer, ForeignKey('categories.id'), primary_key=True)
)

recipe_tag = Table(
    'recipe_tags', Base.metadata,
    Column('recipe_id', Integer, ForeignKey('recipes.id'), primary_key=True),
    Column('category_id', Integer, ForeignKey('tags.id'), primary_key=True)
)

class Recipe(Base):
    __tablename__ = "recipes"
    
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False, index=True)
    description = Column(Text)
    instructions = Column(Text, nullable=False)
    prep_time = Column(Integer)
    cook_time = Column(Integer)
    cooking_time_minutes = Column(Integer, nullable=False)
    servings = Column(Integer)
    difficulty = Column(String)
    ingredients = Column(JSON, nullable=False, default=list)
    image_url = Column(String)
    source_url = Column(String)
    ingredients = Column(JSON, nullable=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    ingredients = Column(JSON, default=list, server_default='[]', nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    average_rating = Column(Float, nullable=True, default=None)
    rating_count = Column(Integer, nullable=False, default=0)
    
    # Relationships
    user = relationship("User", back_populates="recipes")
    categories = relationship("Category", secondary=recipe_category, back_populates="recipes")
    tags = relationship("Tag", secondary=recipe_tag, back_populates="recipes")
    comments = relationship("Comment", back_populates="recipe", cascade="all, delete-orphan")
    ratings = relationship("Rating", back_populates="recipe", cascade="all, delete-orphan")
    nutritional_info = relationship("NutritionalInfo", back_populates="recipe", uselist=False, cascade="all, delete-orphan")
    meal_plans = relationship("MealPlan", back_populates="recipe", cascade="all, delete-orphan")
