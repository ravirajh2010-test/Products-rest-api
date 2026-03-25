"""Authentication routes"""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.auth import UserRegister, UserLogin, LoginResponse
from app.crud.auth import create_user, authenticate_user
from app.security.jwt import create_access_token
from app.exceptions import BadRequestException, UnauthorizedException

router = APIRouter(
    prefix="/auth",
    tags=["auth"],
)


@router.post("/register", response_model=LoginResponse, status_code=status.HTTP_201_CREATED)
def register(user_create: UserRegister, db: Session = Depends(get_db)):
    """Register a new user"""
    try:
        db_user = create_user(db, user_create)
        
        # Generate token
        access_token = create_access_token(
            user_id=db_user.id,
            email=db_user.email,
            is_admin=db_user.is_admin
        )
        
        return LoginResponse(
            access_token=access_token,
            token_type="bearer",
            user={
                "id": db_user.id,
                "email": db_user.email,
                "is_admin": db_user.is_admin,
                "is_active": db_user.is_active
            }
        )
    except BadRequestException as e:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=str(e)
        )


@router.post("/login", response_model=LoginResponse)
def login(user_login: UserLogin, db: Session = Depends(get_db)):
    """Login user and return access token"""
    try:
        db_user = authenticate_user(db, user_login)
        
        # Generate token
        access_token = create_access_token(
            user_id=db_user.id,
            email=db_user.email,
            is_admin=db_user.is_admin
        )
        
        return LoginResponse(
            access_token=access_token,
            token_type="bearer",
            user={
                "id": db_user.id,
                "email": db_user.email,
                "is_admin": db_user.is_admin,
                "is_active": db_user.is_active
            }
        )
    except UnauthorizedException as e:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=str(e)
        )
