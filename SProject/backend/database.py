# filepath: SProject/backend/database.py
"""
Database configuration module for School Management System.
Handles MySQL database connection using SQLAlchemy.
"""

from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# Use SQLite for local development (no MySQL required)
# For production with MySQL, use: DATABASE_URL = "mysql+pymysql://user:pass@localhost:3306/school_db"
DATABASE_URL = "sqlite:///./school.db"

# Create SQLAlchemy engine
# SQLite doesn't need pool_pre_ping or pool_recycle
engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False} if "sqlite" in DATABASE_URL else {"pool_pre_ping": True, "pool_recycle": 3600},
    echo=False  # Set to True for SQL debugging
)

# Create SessionLocal class for database sessions
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Create Base class for models
Base = declarative_base()


def get_db():
    """
    Dependency function to get database session.
    Used in FastAPI routes to access database.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def init_db():
    """
    Initialize database tables.
    Creates all tables defined in models.
    """
    Base.metadata.create_all(bind=engine)