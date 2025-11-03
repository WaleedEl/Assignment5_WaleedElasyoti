# api/dependencies/database.py
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from .config import conf
from urllib.parse import quote_plus

SQLALCHEMY_DATABASE_URL = (
    f"mysql+pymysql://{conf.user}:{quote_plus(conf.password)}@"
    f"{conf.host}:{conf.port}/{conf.database}?charset=utf8mb4"
)

# Good defaults: pre-ping for dropped connections; SQLAlchemy 2.0-style sessions
engine = create_engine(SQLALCHEMY_DATABASE_URL, pool_pre_ping=True, future=True)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, future=True)
Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# NOTE: Create tables from main.py on startup (after importing models) to avoid circular imports.
# Example in main.py:
# from api.dependencies.database import Base, engine
# from api.models import models
# Base.metadata.create_all(bind=engine)
