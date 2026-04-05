from typing import List, Dict, Annotated
from fastapi import APIRouter, Depends
from sqlmodel import select, Session, func
from app.db.session import engine
from app.models.models import Transaction, TransactionType, Role, User
from app.core.deps import CurrentUser, RoleChecker

router = APIRouter()

@router.get("/summary")
def get_dashboard_summary(
    session: Annotated[Session, Depends(lambda: Session(engine))],
    current_user: CurrentUser,
    role_check: Annotated[None, Depends(RoleChecker([Role.ADMIN, Role.ANALYST, Role.VIEWER]))]
):
    query = select(Transaction).where(Transaction.owner_id == current_user.id)
    transactions = session.exec(query).all()
    
    total_income = sum(t.amount for t in transactions if t.type == TransactionType.INCOME)
    total_expenses = sum(t.amount for t in transactions if t.type == TransactionType.EXPENSE)
    net_balance = total_income - total_expenses
    
    category_totals = {}
    for t in transactions:
        category_totals[t.category] = category_totals.get(t.category, 0) + (
            t.amount if t.type == TransactionType.INCOME else -t.amount
        )
        
    recent_activity = sorted(transactions, key=lambda x: x.date, reverse=True)[:5]
    
    return {
        "total_income": total_income,
        "total_expenses": total_expenses,
        "net_balance": net_balance,
        "category_totals": category_totals,
        "recent_activity": recent_activity
    }
