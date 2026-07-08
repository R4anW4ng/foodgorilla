"""Database connection setup (SQLAlchemy → PostgreSQL data layer).

The connection string comes from the DATABASE_URL environment variable,
which docker-compose injects; the schema itself is created by
database/init.sql when the postgres container first starts.
"""

import os

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql://foodgorilla:foodgorilla@db:5432/foodgorilla",
)

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def get_db():
    """FastAPI dependency — yields a session per request."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
