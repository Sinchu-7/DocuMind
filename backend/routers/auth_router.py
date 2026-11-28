from fastapi import APIRouter, HTTPException, Depends, status
from pydantic import BaseModel, EmailStr
from backend.auth import hash_password, verify_password, create_jwt_token
from backend.models.user import User
from typing import List

router = APIRouter()

# In-memory user store for demo; replace with DB in production
_USERS_DB: List[User] = []

class RegisterRequest(BaseModel):
    email: EmailStr
    password: str
    full_name: str | None = None

class LoginRequest(BaseModel):
    email: EmailStr
    password: str

@router.post("/register", status_code=status.HTTP_201_CREATED)
def register(req: RegisterRequest):
    if any(u.email == req.email for u in _USERS_DB):
        raise HTTPException(status_code=400, detail="Email already registered")
    hashed = hash_password(req.password)
    user = User(email=req.email, hashed_password=hashed, full_name=req.full_name)
    _USERS_DB.append(user)
    token = create_jwt_token(user.id, user.email)
    return {"access_token": token, "token_type": "bearer"}

@router.post("/login")
def login(req: LoginRequest):
    user = next((u for u in _USERS_DB if u.email == req.email), None)
    if not user or not verify_password(req.password, user.hashed_password):
        raise HTTPException(status_code=401, detail="Invalid credentials")
    token = create_jwt_token(user.id, user.email)
    return {"access_token": token, "token_type": "bearer"}
