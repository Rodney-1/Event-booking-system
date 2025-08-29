from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from lib.models import Base

# Database configuration
DATABASE_URL = "sqlite:///event_booking.db" 

# Create engine
engine = create_engine(DATABASE_URL, echo=False)  

# Create session factory
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def create_tables():
    """Create all tables in the database"""
    Base.metadata.create_all(bind=engine)
    print("Database tables created successfully!")

def create_session():
    """Create and return a new database session"""
    return SessionLocal()

def get_engine():
    """Return the database engine"""
    return engine