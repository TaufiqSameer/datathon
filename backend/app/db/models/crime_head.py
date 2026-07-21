from sqlalchemy import Column, Integer, String

from app.db.database import Base


class CrimeHead(Base):
    __tablename__ = "crime_head"

    id = Column(Integer, primary_key=True)

    name = Column(String(100), nullable=False)