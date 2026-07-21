from sqlalchemy import Column, Integer, String

from app.db.database import Base


class Court(Base):
    __tablename__ = "court"

    id = Column(Integer, primary_key=True)

    name = Column(String(100), nullable=False)