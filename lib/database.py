from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from lib.models import Base

DATABASE_URL = "sqlite:///event_booking.db"

engine = create_engine(DATABASE_URL, echo=False)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def get_session():
    return SessionLocal()

def create_tables():
    Base.metadata.create_all(bind=engine)
    print("Database tables created.")

def get_engine():
    return engine