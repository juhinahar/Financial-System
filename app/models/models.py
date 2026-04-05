from typing import Optional, List
from enum import Enum
from sqlmodel import SQLModel, Field, Relationship
from datetime import datetime

class Role(str, Enum):
    VIEWER = "viewer"
    ANALYST = "analyst"
    ADMIN = "admin"

class TransactionType(str, Enum):
    INCOME = "income"
    EXPENSE = "expense"

class UserBase(SQLModel):
    username: str = Field(index=True, unique=True)
    is_active: bool = True
    role: Role = Role.VIEWER

class User(UserBase, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    hashed_password: str

    transactions: List["Transaction"] = Relationship(back_populates="owner")

class TransactionBase(SQLModel):
    amount: float
    type: TransactionType
    category: str
    date: datetime = Field(default_factory=datetime.utcnow)
    notes: Optional[str] = None

class Transaction(TransactionBase, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    owner_id: int = Field(foreign_key="user.id")

    owner: User = Relationship(back_populates="transactions")
