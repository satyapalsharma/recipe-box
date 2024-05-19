from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from src.backend.database import get_db
from src.backend.schemas.user import UserCreate, User as UserSchema
from src.backend.services.auth_service import AuthService
from src.backend.utils.errors import UnauthorizedException

router = APIRouter()
auth_service = AuthService()
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="api/auth/login")

@router.post("/register", response_model=UserSchema, status_code=status.HTTP_201_CREATED)
def register(user: UserCreate, db: Session = Depends(get_db)):
    return auth_service.register(db, user)

@router.post("/login")
def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    return auth_service.login(db, form_data.username, form_data.password)

@router.get("/me", response_model=UserSchema)
def get_current_user(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)):
    try:
        return auth_service.get_current_user(db, token)
    except UnauthorizedException:
        raise HTTPException(status_code=401, detail="Invalid authentication credentials")
