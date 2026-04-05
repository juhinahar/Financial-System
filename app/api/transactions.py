from typing import List, Optional, Annotated
from datetime import datetime
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlmodel import select, Session, col
from app.db.session import engine
from app.models.models import Transaction, TransactionType, Role, User, TransactionBase
from app.core.deps import CurrentUser, RoleChecker

router = APIRouter()

@router.get("/", response_model=List[Transaction])
def read_transactions(
    session: Annotated[Session, Depends(lambda: Session(engine))],
    current_user: CurrentUser,
    limit: int = 100,
    offset: int = 0,
    start_date: Optional[datetime] = None,
    end_date: Optional[datetime] = None,
    transaction_type: Optional[TransactionType] = None,
    category: Optional[str] = None
):
    query = select(Transaction).where(Transaction.owner_id == current_user.id)
    
    if start_date:
        query = query.where(Transaction.date >= start_date)
    if end_date:
        query = query.where(Transaction.date <= end_date)
    if transaction_type:
        query = query.where(Transaction.type == transaction_type)
    if category:
        query = query.where(Transaction.category == category)
        
    return session.exec(query.offset(offset).limit(limit)).all()

@router.post("/", response_model=Transaction)
def create_transaction(
    transaction: TransactionBase,
    session: Annotated[Session, Depends(lambda: Session(engine))],
    current_user: CurrentUser,
    role_check: Annotated[None, Depends(RoleChecker([Role.ADMIN, Role.ANALYST]))]
):
    db_transaction = Transaction.from_orm(transaction)
    db_transaction.owner_id = current_user.id
    session.add(db_transaction)
    session.commit()
    session.refresh(db_transaction)
    return db_transaction

@router.put("/{transaction_id}", response_model=Transaction)
def update_transaction(
    transaction_id: int,
    transaction_data: TransactionBase,
    session: Annotated[Session, Depends(lambda: Session(engine))],
    current_user: CurrentUser,
    role_check: Annotated[None, Depends(RoleChecker([Role.ADMIN]))]
):
    db_transaction = session.get(Transaction, transaction_id)
    if not db_transaction or db_transaction.owner_id != current_user.id:
        raise HTTPException(status_code=404, detail="Transaction not found")
        
    for key, value in transaction_data.dict(exclude_unset=True).items():
        setattr(db_transaction, key, value)
        
    session.add(db_transaction)
    session.commit()
    session.refresh(db_transaction)
    return db_transaction

@router.delete("/{transaction_id}")
def delete_transaction(
    transaction_id: int,
    session: Annotated[Session, Depends(lambda: Session(engine))],
    current_user: CurrentUser,
    role_check: Annotated[None, Depends(RoleChecker([Role.ADMIN]))]
):
    db_transaction = session.get(Transaction, transaction_id)
    if not db_transaction or db_transaction.owner_id != current_user.id:
        raise HTTPException(status_code=404, detail="Transaction not found")
        
    session.delete(db_transaction)
    session.commit()
    return {"status": "success"}
