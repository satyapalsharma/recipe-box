from sqlalchemy.orm import Session
from src.backend.schemas.user import UserCreate
from src.backend.models.user import User
from src.backend.utils.security import get_password_hash, verify_password, create_access_token, decode_access_token
from src.backend.utils.errors import RecipeBoxException
from src.backend.utils.logger import logger

class AuthService:
    def register(self, db: Session, user: UserCreate):
        db_user = db.query(User).filter(User.email == user.email).first()
        if db_user:
            raise RecipeBoxException("Email already registered", status_code=400)
        
        db_user = db.query(User).filter(User.username == user.username).first()
        if db_user:
            raise RecipeBoxException("Username already taken", status_code=400)
        
        hashed_password = get_password_hash(user.password)
        db_user = User(
            email=user.email,
            username=user.username,
            full_name=user.full_name,
            hashed_password=hashed_password
        )
        db.add(db_user)
        db.commit()
        db.refresh(db_user)
        logger.info(f"User registered: {user.username}")
        return db_user
    
    def login(self, db: Session, username: str, password: str):
        user = db.query(User).filter(User.username == username).first()
        if not user or not verify_password(password, user.hashed_password):
            raise RecipeBoxException("Invalid credentials", status_code=401)
        
        access_token = create_access_token(data={"sub": user.username})
        logger.info(f"User logged in: {username}")
        return {"access_token": access_token, "token_type": "bearer"}
    
    def get_current_user(self, db: Session, token: str):
        payload = decode_access_token(token)
        if payload is None:
            raise RecipeBoxException("Invalid token", status_code=401)
        
        username = payload.get("sub")
        if username is None:
            raise RecipeBoxException("Invalid token", status_code=401)
        
        user = db.query(User).filter(User.username == username).first()
        if user is None:
            raise RecipeBoxException("User not found", status_code=401)
        
        return user
