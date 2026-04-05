from sqlmodel import create_engine, SQLModel, Session
from app.core.config import settings

engine = create_engine(settings.DATABASE_URL, connect_args={"check_same_thread": False})

def create_db_and_tables():
    from app.models.models import User, Transaction
    SQLModel.metadata.create_all(engine)

def get_session():
    with Session(engine) as session:
        yield session
