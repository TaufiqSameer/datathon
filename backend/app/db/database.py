from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker
from app.core.config import settings
if settings.database_url.startswith("sqlite"):
    engine = create_engine(
        settings.database_url,
        connect_args={"check_same_thread": False},
    )
else:
    engine = create_engine(settings.database_url)
SessionLocal = sessionmaker(
    autoflush=False,
    autocommit=False,
    bind=engine
)
Base = declarative_base()
import app.db.models


def get_db():
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()