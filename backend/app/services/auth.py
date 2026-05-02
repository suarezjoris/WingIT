from sqlalchemy.orm import Session
from fastapi import HTTPException
from app.models.user import User                                                   
from app.schemas.user import UserCreate                   
from app.core.security import hash_password, verify_password

def create_user(db: Session, user_data: UserCreate):
    if db.query(User).filter(User.email == user_data.email).first():
        raise HTTPException(status_code=409, detail="Email already registered")
    if db.query(User).filter(User.username == user_data.username).first():
        raise HTTPException(status_code=409, detail="Username already registered")
    user = User(
      username=user_data.username,
      email=user_data.email,
      hashed_password=hash_password(user_data.password),
      country=user_data.country,
      )                       
    db.add(user)
    db.commit()
    db.refresh(user)
        
    return user

def authenticate_user(db: Session, email: str, password: str):
      user = db.query(User).filter(User.email == email).first()                      
      if not user:                                             
          return None
      if not verify_password(password, user.hashed_password):                        
          return None                                        
      return user