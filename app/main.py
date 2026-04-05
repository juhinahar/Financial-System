from typing import Annotated
from fastapi import FastAPI, Depends, APIRouter, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from app.api import auth, transactions, dashboard
from app.db.session import create_db_and_tables, engine
from app.core.config import settings
from app.models.models import User, Role
from app.core.deps import check_admin, CurrentUser
from sqlmodel import Session, select

app = FastAPI(
    title=settings.PROJECT_NAME,
    openapi_url=f"{settings.API_V1_STR}/openapi.json",
    description="Finance Dashboard Backend with Role-Based Access Control"
)

# Set up CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Adjust in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Startup event to create tables
@app.on_event("startup")
def on_startup():
    create_db_and_tables()

# Include routers
app.include_router(auth.router, prefix=f"{settings.API_V1_STR}", tags=["auth"])
app.include_router(transactions.router, prefix=f"{settings.API_V1_STR}/transactions", tags=["transactions"])
app.include_router(dashboard.router, prefix=f"{settings.API_V1_STR}/dashboard", tags=["dashboard"])

# User Management (Admin Only)
@app.get(f"{settings.API_V1_STR}/users", tags=["users"], dependencies=[Depends(check_admin)])
def list_users(
    session: Annotated[Session, Depends(lambda: Session(engine))],
    current_user: CurrentUser
):
    return session.exec(select(User)).all()

@app.patch(f"{settings.API_V1_STR}/users/{{user_id}}/role", tags=["users"], dependencies=[Depends(check_admin)])
def update_user_role(
    user_id: int,
    role: Role,
    session: Annotated[Session, Depends(lambda: Session(engine))],
    current_user: CurrentUser
):
    db_user = session.get(User, user_id)
    if not db_user:
        raise HTTPException(status_code=404, detail="User not found")
    db_user.role = role
    session.add(db_user)
    session.commit()
    session.refresh(db_user)
    return db_user

@app.get("/")
def root():
    return {"message": "Finance Dashboard API is running. Visit /docs for Swagger UI."}
