from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db.session import get_db 
from app.schemas.user import UserCreate, UserLogin, UserResponse
from app.services.auth import create_user, authenticate_user
from fastapi import APIRouter, Depends, HTTPException
from app.core.security import create_access_token

router = APIRouter(prefix="/auth", tags=["auth"])

@router.post("/signup")
async def signup(user_data: UserCreate, db: Session = Depends(get_db)):
    user = create_user(db, user_data)
    return user

@router.post("/login")
async def login(user_data: UserLogin, db: Session = Depends(get_db)):
    user = authenticate_user(db, user_data.email, user_data.password)
    if not user:                                                     
          raise HTTPException(status_code=401, detail="Invalid credentials")         
    token = create_access_token(str(user.id))                             
    return {"access_token": token, "token_type": "bearer"}