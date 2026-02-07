"""Authentication routes."""

from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session as SQLSession
from pydantic import BaseModel
from app.database import get_db
from app.models import User
import hashlib
import traceback

router = APIRouter()


class SignupRequest(BaseModel):
    username: str
    email: str = None
    password: str


class LoginRequest(BaseModel):
    username: str
    password: str


class UserResponse(BaseModel):
    id: int
    username: str
    email: str = None
    account_balance: float = 10000.0
    total_pnl: float = 0.0

    class Config:
        from_attributes = True


def hash_password(password: str) -> str:
    """Hash password using SHA-256."""
    return hashlib.sha256(password.encode()).hexdigest()


@router.post("/auth/signup", response_model=UserResponse)
async def signup(request: SignupRequest, db: SQLSession = Depends(get_db)):
    """Register a new user."""
    try:
        # Check if user exists
        existing = db.query(User).filter(User.username == request.username).first()
        if existing:
            raise HTTPException(status_code=400, detail="Username already exists")
        
        # Use email if provided, otherwise use username@trading.local
        email = request.email if request.email else f"{request.username}@trading.local"
        
        existing_email = db.query(User).filter(User.email == email).first()
        if existing_email:
            raise HTTPException(status_code=400, detail="Email already exists")
        
        # Create new user
        user = User(
            username=request.username,
            email=email,
            password_hash=hash_password(request.password),
            account_balance=10000.0,
            total_pnl=0.0
        )
        db.add(user)
        db.commit()
        db.refresh(user)
        
        return user
    except HTTPException:
        raise
    except Exception as e:
        print(f"Signup error: {str(e)}")
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=f"Signup failed: {str(e)}")


@router.post("/auth/login", response_model=UserResponse)
async def login(request: LoginRequest, db: SQLSession = Depends(get_db)):
    """Login user."""
    try:
        user = db.query(User).filter(User.username == request.username).first()
        
        if not user:
            raise HTTPException(status_code=401, detail="Invalid credentials")
        
        if user.password_hash != hash_password(request.password):
            raise HTTPException(status_code=401, detail="Invalid credentials")
        
        return user
    except HTTPException:
        raise
    except Exception as e:
        print(f"Login error: {str(e)}")
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=f"Login failed: {str(e)}")


@router.get("/auth/user/{user_id}", response_model=UserResponse)
async def get_user(user_id: int, db: SQLSession = Depends(get_db)):
    """Get user by ID."""
    try:
        user = db.query(User).filter(User.id == user_id).first()
        
        if not user:
            raise HTTPException(status_code=404, detail="User not found")
        
        return user
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
