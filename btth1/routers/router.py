from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from services.service import register_user, login_user, get_user
from schemas.schema import RegisterCreate, LoginRequest, TokenResponse
from sqlalchemy.orm import Session
from database import get_db

router = APIRouter(
    prefix="/api",
    tags=["Authentication"]
)
security = HTTPBearer()

@router.post("/register")
def register(user: RegisterCreate, db: Session = Depends(get_db)):
    new_user = register_user(user, db)
    return {
        "message": "Đăng ký tài khoản mới thành công",
        "username": new_user.username
    }

@router.post("/login")
def login(user: LoginRequest, db: Session=Depends(get_db)):
    access_token = login_user(user.username, user.password, db)
    if not access_token:
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, "Invalid username or password")
    return {
        "access_token": access_token,
        "token_type": "bearer",
        "expires_in": 1800
    }


@router.get("/profile")
def get_profile(header: HTTPAuthorizationCredentials = Depends(security), db: Session=Depends(get_db)):
    token = header.credentials
    username = get_user(token)
    return {"message" : f"Welcome, {username}!"}