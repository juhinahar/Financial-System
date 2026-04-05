from datetime import timedelta
from typing import Annotated
from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlmodel import select, Session
from app.core.config import settings
from app.core.security import create_access_token, get_password_hash, verify_password
from app.db.session import engine
from app.models.models import User, Role

router = APIRouter()

@router.post("/login/access-token")
def login_access_token(
    session: Annotated[Session, Depends(lambda: Session(engine))],
    form_data: Annotated[OAuth2PasswordRequestForm, Depends()],
):
    user = session.exec(select(User).where(User.username == form_data.username)).first()
    if not user or not verify_password(form_data.password, user.hashed_password):
        raise HTTPException(status_code=400, detail="Incorrect username or password")
    if not user.is_active:
        raise HTTPException(status_code=400, detail="Inactive user")
    access_token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    return {
        "access_token": create_access_token(user.id, expires_delta=access_token_expires),
        "token_type": "bearer",
    }

@router.post("/signup", response_model=User)
def create_user(
    username: str,
    password: str,
):
    with Session(engine) as session:
        user = session.exec(select(User).where(User.username == username)).first()
        if user:
            raise HTTPException(status_code=400, detail="User already exists")
        
        # Determine initial role: First user is admin, others are viewers
        has_users = session.exec(select(User)).first()
        role = Role.ADMIN if not has_users else Role.VIEWER
        
        db_user = User(
            username=username,
            hashed_password=get_password_hash(password),
            role=role,
            is_active=True
        )
        session.add(db_user)
        session.commit()
        session.refresh(db_user)
        return db_user
