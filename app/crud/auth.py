"""CRUD operations for user authentication"""
from sqlalchemy.orm import Session
from sqlalchemy import select
from passlib.context import CryptContext
from app.models.user import User
from app.schemas.auth import UserRegister, UserLogin
from app.exceptions import BadRequestException, UnauthorizedException

# Password hashing context
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def hash_password(password: str) -> str:
    """Hash a password using bcrypt"""
    return pwd_context.hash(password)


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Verify a plain password against hashed password"""
    return pwd_context.verify(plain_password, hashed_password)


def create_user(db: Session, user_create: UserRegister) -> User:
    """Create a new user"""
    # Check if user already exists
    existing_user = db.execute(
        select(User).where(User.email == user_create.email)
    ).first()
    
    if existing_user:
        raise BadRequestException(f"User with email {user_create.email} already exists")
    
    # Hash password
    password_hash = hash_password(user_create.password)
    
    # Create user
    db_user = User(
        email=user_create.email,
        password_hash=password_hash,
        is_admin=False,
        is_active=True
    )
    
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user


def authenticate_user(db: Session, user_login: UserLogin) -> User:
    """Authenticate user by email and password"""
    # Find user by email
    user = db.execute(
        select(User).where(User.email == user_login.email)
    ).scalar()
    
    if not user:
        raise UnauthorizedException("Invalid email or password")
    
    if not user.is_active:
        raise UnauthorizedException("User account is inactive")
    
    # Verify password
    if not verify_password(user_login.password, user.password_hash):
        raise UnauthorizedException("Invalid email or password")
    
    return user


def get_user_by_id(db: Session, user_id: int) -> User:
    """Get user by ID"""
    user = db.execute(
        select(User).where(User.id == user_id)
    ).scalar()
    
    if not user:
        raise BadRequestException(f"User with ID {user_id} not found")
    
    return user


def get_user_by_email(db: Session, email: str) -> User:
    """Get user by email"""
    user = db.execute(
        select(User).where(User.email == email)
    ).scalar()
    
    return user
