
# database.py

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
import os

# --------------------------------------------------
# Read PostgreSQL URL from Hugging Face Secrets
# --------------------------------------------------
# Example:
# postgresql://username:password@host:port/database

DATABASE_URL = os.getenv("POSTGRES_URL")

if DATABASE_URL is None:
    raise ValueError("POSTGRES_URL is not set in Hugging Face Secrets")

# --------------------------------------------------
# Create SQLAlchemy Engine
# --------------------------------------------------
engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True,
    pool_size=5,
    max_overflow=10
)

# --------------------------------------------------
# Session Factory
# --------------------------------------------------
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

# --------------------------------------------------
# Base Class for Models
# --------------------------------------------------
Base = declarative_base()

# --------------------------------------------------
# Dependency for DB Session (used in Flask routes)
# --------------------------------------------------
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
