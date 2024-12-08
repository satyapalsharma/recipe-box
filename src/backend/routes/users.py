from fastapi import APIRouter, Depends, HTTPException, Query, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session

from src.backend.database import get_db
from src.backend.schemas.profile import ProfileUpdate, UserProfile
from src.backend.schemas.user import User as UserSchema, UserUpdate
from src.backend.services.auth_service import AuthService
from src.backend.services.user_service import UserService
from src.backend.utils.errors import UnauthorizedException

router = APIRouter()
user_service = UserService()
auth_service = AuthService()
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="api/auth/login")


@router.get("/{user_id}", response_model=UserSchema)
def get_user(user_id: int, db: Session = Depends(get_db)):
    return user_service.get_by_id(db, user_id)


@router.put("/{user_id}", response_model=UserSchema)
def update_user(
    user_id: int, user: UserUpdate, db: Session = Depends(get_db)
):
    return user_service.update(db, user_id, user)


@router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_user(user_id: int, db: Session = Depends(get_db)):
    user_service.delete(db, user_id)
    return None


@router.get("/{user_id}/profile", response_model=UserProfile)
def get_user_profile(
    user_id: int,
    skip: int = Query(0, ge=0),
    limit: int = Query(20, ge=1, le=100),
    db: Session = Depends(get_db),
):
    return user_service.get_profile(db, user_id, skip, limit)


@router.put("/me/profile", response_model=UserSchema)
def update_my_profile(
    profile_update: ProfileUpdate,
    token: str = Depends(oauth2_scheme),
    db: Session = Depends(get_db),
):
    try:
        current_user = auth_service.get_current_user(db, token)
    except UnauthorizedException as exc:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid authentication credentials",
        ) from exc
    return user_service.update_profile(db, current_user.id, profile_update)
